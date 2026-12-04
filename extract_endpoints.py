
#!/usr/bin/env python3

"""
Extract endpoint inventory from Phase 2 / Phase 3 CSV files
and Swagger JSON.

Output:
    endpoint_inventory.csv
"""

import argparse
import csv
import json
import re

from pathlib import Path
from collections import defaultdict
from urllib.parse import urlsplit, unquote


HTTP_METHODS = {
    "GET", "POST", "PUT", "PATCH",
    "DELETE", "HEAD", "OPTIONS", "TRACE"
}

OUTPUT_FIELDS = [
    "Endpoint",
    "Method",
    "HTTP Status Codes",
    "Discovery Sources",
    "Swagger Documented",
    "Verification Status"
]


def get_value(row, *names):
    """Get a CSV field using case-insensitive column matching."""

    lookup = {
        str(k).strip().lower(): str(v or "").strip()
        for k, v in row.items()
        if k is not None
    }

    for name in names:
        value = lookup.get(name.lower())

        if value:
            return value

    return ""


def normalize_path(value):
    """Normalize URLs to application-relative endpoint paths."""

    if not value:
        return None

    parts = urlsplit(value.strip())

    path = unquote(parts.path or "/")

    if not path.startswith("/"):
        path = "/" + path

    path = re.sub(r"/+", "/", path)

    # Remove local Tomcat deployment context.
    if path == "/altoromutual":
        path = "/"

    elif path.startswith("/altoromutual/"):
        path = path[len("/altoromutual"):]

    return path or "/"


def create_record():
    return {
        "sources": set(),
        "statuses": set(),
        "swagger": False
    }


def get_verification_status(record):
    """Classify endpoints based on observed HTTP responses."""

    numeric_statuses = []

    for status in record["statuses"]:

        match = re.match(r"^(\d{3})\b", status)

        if match:
            numeric_statuses.append(int(match.group(1)))

    if any(200 <= s < 400 for s in numeric_statuses):
        return "Observed - HTTP 2xx/3xx"

    if any(s in (401, 403, 405) for s in numeric_statuses):
        return "Observed - Access/Method Restricted"

    if any(s >= 500 for s in numeric_statuses):
        return "Observed - Server Error"

    if numeric_statuses and all(
        s in (404, 410) for s in numeric_statuses
    ):
        return "Unconfirmed - HTTP 404/410"

    if record["swagger"]:
        return "Documented - Swagger"

    return "Unconfirmed - Review Required"


def main():

    parser = argparse.ArgumentParser(
        description="Extract Endpoint Inventory"
    )

    parser.add_argument(
        "csv_files",
        nargs="+",
        help="Phase 2 and Phase 3 CSV files"
    )

    parser.add_argument(
        "--swagger",
        default="swagger_properties.json",
        help="Swagger JSON file"
    )

    parser.add_argument(
        "--output",
        default="endpoint_inventory.csv",
        help="Output CSV file"
    )

    args = parser.parse_args()

    endpoints = defaultdict(create_record)

    # ==================================================
    # Step 1: Extract endpoints from CSV files
    # ==================================================

    for filename in args.csv_files:

        file_path = Path(filename)

        if not file_path.exists():
            print(f"WARNING: File not found: {filename}")
            continue

        with file_path.open(
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                url = get_value(
                    row,
                    "URL",
                    "Request URL",
                    "Full URL",
                    "URI",
                    "Endpoint",
                    "Path"
                )

                method = get_value(
                    row,
                    "Method",
                    "HTTP Method",
                    "Verb"
                ).upper()

                if not url or method not in HTTP_METHODS:
                    continue

                endpoint = normalize_path(url)

                if not endpoint:
                    continue

                key = (endpoint, method)

                record = endpoints[key]

                record["sources"].add(file_path.name)

                status = get_value(
                    row,
                    "Code",
                    "Status",
                    "Status Code",
                    "HTTP Status"
                )

                if status:
                    record["statuses"].add(status)

        print(f"CSV processed: {filename}")

    # ==================================================
    # Step 2: Extract endpoints from Swagger JSON
    # ==================================================

    swagger_file = Path(args.swagger)

    if swagger_file.exists():

        with swagger_file.open(
            encoding="utf-8-sig"
        ) as file:

            swagger = json.load(file)

        base_path = swagger.get("basePath", "") or ""

        for path, path_item in swagger.get(
            "paths", {}
        ).items():

            if not isinstance(path_item, dict):
                continue

            endpoint = normalize_path(
                base_path.rstrip("/") + "/" + path.lstrip("/")
            )

            for method, operation in path_item.items():

                method = method.upper()

                if method not in HTTP_METHODS:
                    continue

                if not isinstance(operation, dict):
                    continue

                key = (endpoint, method)

                record = endpoints[key]

                record["sources"].add(
                    swagger_file.name
                )

                record["swagger"] = True

        print(f"Swagger processed: {swagger_file}")

    else:
        print(
            f"WARNING: Swagger file not found: "
            f"{swagger_file}"
        )

    # ==================================================
    # Step 3: Generate endpoint_inventory.csv
    # ==================================================

    output_rows = []

    for (endpoint, method), record in sorted(
        endpoints.items()
    ):

        output_rows.append({
            "Endpoint": endpoint,
            "Method": method,
            "HTTP Status Codes": "; ".join(
                sorted(record["statuses"])
            ),
            "Discovery Sources": "; ".join(
                sorted(record["sources"])
            ),
            "Swagger Documented": (
                "Yes" if record["swagger"] else "No"
            ),
            "Verification Status": (
                get_verification_status(record)
            )
        })

    with open(
        args.output,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=OUTPUT_FIELDS
        )

        writer.writeheader()
        writer.writerows(output_rows)

    # ==================================================
    # Step 4: Print summary
    # ==================================================

    total = len(output_rows)

    documented = sum(
        1 for row in output_rows
        if row["Swagger Documented"] == "Yes"
    )

    observed = sum(
        1 for row in output_rows
        if row["Verification Status"].startswith("Observed")
    )

    unconfirmed = sum(
        1 for row in output_rows
        if row["Verification Status"].startswith("Unconfirmed")
    )

    print()
    print("========== ENDPOINT INVENTORY ==========")
    print(f"Total Endpoint + Method records: {total}")
    print(f"Swagger documented: {documented}")
    print(f"Observed: {observed}")
    print(f"Unconfirmed: {unconfirmed}")
    print(f"Output: {args.output}")
    print("========================================")


if __name__ == "__main__":
    main()

