#!/usr/bin/env python3
"""Extract observed URL parameters and documented Swagger parameters into CSV.

Usage: python3 extract_parameters.py altoroj_active.csv phase3_directory_fuzzing.csv html_endpoints_checked.csv --swagger swagger_properties.json
"""
import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl, unquote

FIELDS = ['Endpoint','Method','Parameter','Location','Data Type','Required','Source','Evidence','Notes']
REVIEW_FIELDS = ['Endpoint','Method','Source','Reason']
HTTP_METHODS = {'GET','POST','PUT','PATCH','DELETE','HEAD','OPTIONS','TRACE'}


def get_ci(row, *names):
    lookup = {str(k).strip().lower(): str(v or '').strip() for k,v in row.items() if k is not None}
    return next((lookup[n.lower()] for n in names if lookup.get(n.lower())), '')


def normalize_path(path):
    path = unquote(path or '/')
    path = re.sub(r'/+', '/', path)
    if path.startswith('/altoromutual/'):
        path = path[len('/altoromutual'):]
    return path or '/'


def parse_url(url):
    if not url:
        return None
    parts = urlsplit(url.strip())
    path = parts.path or '/'
    if not path.startswith('/'):
        path = '/' + path
    return normalize_path(path), parts.query


def resolve_ref(schema, definitions):
    seen = set()
    while isinstance(schema, dict) and '$ref' in schema:
        ref = schema['$ref']
        if ref in seen or not ref.startswith('#/definitions/'):
            break
        seen.add(ref)
        schema = definitions.get(ref.rsplit('/',1)[-1], {})
    return schema if isinstance(schema, dict) else {}


def schema_type(schema):
    if not isinstance(schema, dict):
        return 'Unknown'
    if '$ref' in schema:
        return schema['$ref'].rsplit('/',1)[-1]
    t = schema.get('type')
    return f"array[{schema_type(schema.get('items', {}))}]" if t == 'array' else (t or 'Unknown')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('csv_files', nargs='+', help='Endpoint CSV files')
    ap.add_argument('--swagger', default='swagger_properties.json', help='Swagger 2.0 JSON file (optional)')
    ap.add_argument('--output', default='parameter_inventory.csv')
    ap.add_argument('--review', default='parameter_review.csv')
    args = ap.parse_args()

    inventory = {}
    review = set()
    observed = set()
    sources_by_endpoint = defaultdict(set)

    def add(endpoint, method, parameter, location, dtype, required, source, evidence='', notes=''):
        key = (endpoint, method, parameter, location)
        if key in inventory:
            old = inventory[key]
            old['Source'] = '; '.join(sorted(set(old['Source'].split('; ')) | {source}))
            if old['Data Type'] == 'Unknown' and dtype != 'Unknown': old['Data Type'] = dtype
            if old['Required'] == 'Unknown' and required != 'Unknown': old['Required'] = required
            return
        inventory[key] = dict(zip(FIELDS, [endpoint,method,parameter,location,dtype,required,source,evidence,notes]))

    for filename in args.csv_files:
        p = Path(filename)
        if not p.exists():
            print(f'WARNING: CSV not found: {p}')
            continue
        with p.open(encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                print(f'WARNING: No CSV header: {p}')
                continue
            for row in reader:
                url = get_ci(row, 'URL','Request URL','Full URL','URI','Endpoint','Path')
                method = get_ci(row, 'Method','HTTP Method','Verb').upper()
                if method not in HTTP_METHODS or not url:
                    continue
                parsed = parse_url(url)
                if not parsed:
                    continue
                endpoint, query = parsed
                source = p.name
                observed.add((endpoint, method))
                sources_by_endpoint[(endpoint,method)].add(source)
                code = get_ci(row,'Code','Status','Status Code','HTTP Status')
                for key, val in parse_qsl(query, keep_blank_values=True):
                    add(endpoint,method,key,'Query','Unknown','Unknown',source,
                        f'HTTP {code}' if code else 'Observed URL',
                        'Observed value present; type and required status not inferred')
                if method in {'POST','PUT','PATCH'}:
                    review.add((endpoint,method,source,'Request body unavailable in URL-only CSV; inspect raw request / HTML form'))
                elif not query:
                    review.add((endpoint,method,source,'No URL parameters observed; inspect HTML forms, headers and other requests'))

    swagger_path = Path(args.swagger)
    if swagger_path.exists():
        with swagger_path.open(encoding='utf-8-sig') as f:
            spec = json.load(f)
        definitions = spec.get('definitions', {})
        base = spec.get('basePath','') or ''
        for path, path_item in spec.get('paths', {}).items():
            if not isinstance(path_item,dict): continue
            endpoint = normalize_path(base.rstrip('/') + '/' + path.lstrip('/'))
            for method, operation in path_item.items():
                if method.upper() not in HTTP_METHODS or not isinstance(operation,dict): continue
                method = method.upper()
                source = swagger_path.name
                params = list(path_item.get('parameters', [])) + list(operation.get('parameters', []))
                found = False
                for param in params:
                    if not isinstance(param,dict): continue
                    if '$ref' in param:
                        refname = param['$ref'].rsplit('/',1)[-1]
                        param = spec.get('parameters', {}).get(refname, param)
                    name = param.get('name','')
                    where = param.get('in','')
                    required = 'Yes' if param.get('required',False) else 'No'
                    schema = param.get('schema', {})
                    if where == 'body':
                        resolved = resolve_ref(schema, definitions)
                        properties = resolved.get('properties', {})
                        required_fields = set(resolved.get('required', []))
                        if properties:
                            for prop, detail in properties.items():
                                add(endpoint,method,prop,'JSON Body',schema_type(detail),
                                    'Yes' if prop in required_fields else 'Unknown',source,
                                    'Swagger schema', 'Field required only if explicitly declared')
                                found = True
                        else:
                            add(endpoint,method,name or 'body','Body',schema_type(schema),required,source,
                                'Swagger body schema','Nested fields not specified or not resolved')
                            found = True
                    else:
                        loc = {'query':'Query','path':'Path','header':'Header','formData':'Form Body','cookie':'Cookie'}.get(where,where or 'Unknown')
                        add(endpoint,method,name,loc,param.get('type',schema_type(schema)),required,source,'Swagger parameter')
                        found = True
                if not found:
                    review.add((endpoint,method,source,'Swagger operation has no explicit parameter definitions'))
        print(f'Swagger parsed: {swagger_path}')
    else:
        print(f'INFO: Swagger not found: {swagger_path} (URL-only extraction completed)')

    for endpoint,method in observed:
        if not any(k[0] == endpoint and k[1] == method for k in inventory):
            for src in sources_by_endpoint[(endpoint,method)]:
                review.add((endpoint,method,src,'No parameters identified from available sources'))

    rows = sorted(inventory.values(),key=lambda r:(r['Endpoint'],r['Method'],r['Location'],r['Parameter']))
    with open(args.output,'w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=FIELDS);writer.writeheader();writer.writerows(rows)
    with open(args.review,'w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f);writer.writerow(REVIEW_FIELDS)
        writer.writerows(sorted(review))
    print(f'Extracted {len(rows)} unique parameters -> {args.output}')
    print(f'Flagged {len(review)} review items -> {args.review}')
    print('NOTE: URL-only CSV cannot reveal POST body fields; Swagger coverage is documentation, not runtime proof.')

if __name__ == '__main__':
    main()

