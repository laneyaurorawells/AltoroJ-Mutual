import base64
import csv
import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from urllib.parse import urljoin, urlsplit, parse_qs
from bs4 import BeautifulSoup

XML_FILE = "backup/altoroj_burp.xml"
OUTPUT_FILE = "html_endpoints.csv"

tree = ET.parse(XML_FILE)
items = tree.getroot().findall("item")

burp_paths = set()
records = defaultdict(lambda: {"sources": set(), "parameters": set()})

for item in items:
    url = item.findtext("url", "")
    if url:
        burp_paths.add(urlsplit(url).path)

def record(source, target, method="GET", parameters=None):
    if not target or target.startswith(("#", "javascript:", "mailto:", "tel:")):
        return

    absolute = urljoin(source, target)
    parsed = urlsplit(absolute)

    if parsed.scheme not in ("http", "https"):
        return

    if parsed.netloc != urlsplit(source).netloc:
        return

    path = parsed.path or "/"
    key = (path, method.upper())
    records[key]["sources"].add(source)
    records[key]["parameters"].update(parse_qs(parsed.query, keep_blank_values=True))
    records[key]["parameters"].update(parameters or [])

for item in items:
    source = item.findtext("url", "")
    response = item.find("response")

    if not source or response is None or not response.text:
        continue

    try:
        raw = base64.b64decode(response.text) if response.get("base64") == "true" else response.text.encode()
        parts = re.split(rb"\r?\n\r?\n", raw, maxsplit=1)

        if len(parts) != 2:
            continue

        html = parts[1].decode("utf-8", errors="replace")
        soup = BeautifulSoup(html, "html.parser")

        for form in soup.find_all("form"):
            action = form.get("action") or source
            method = form.get("method", "GET")
            params = [
                field.get("name")
                for field in form.find_all(["input", "select", "textarea", "button"])
                if field.get("name")
            ]
            record(source, action, method, params)

        for tag, attr in [
            ("a", "href"),
            ("iframe", "src"),
            ("script", "src"),
        ]:
            for element in soup.find_all(tag):
                if element.get(attr):
                    record(source, element[attr])

        for button in soup.find_all(["button", "input"]):
            if button.get("formaction"):
                record(source, button["formaction"], button.get("formmethod", "GET"))

    except Exception as e:
        print(f"Error processing {source}: {e}")

with open(OUTPUT_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Endpoint", "Method", "Parameters", "Source Pages", "Status"])

    for (path, method), data in sorted(records.items()):
        status = "Already in Burp" if path in burp_paths else "Candidate - Verify"
        writer.writerow([
            path,
            method,
            ", ".join(sorted(data["parameters"])),
            "; ".join(sorted(data["sources"])),
            status,
        ])

print(f"Processed {len(items)} Burp records")
print(f"Extracted {len(records)} endpoint/method combinations")
print(f"Saved results to {OUTPUT_FILE}")

