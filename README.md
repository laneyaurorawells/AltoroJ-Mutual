# AltoroJ-Mutual

## Reconnaissance


## Application Mapping

### Enumerate all the modules, endpoints and functions

#### Manually go over all the functions on the website demo.testfire.net
#### Use ZAP -> Spidering
#### Use ZAP -> Ajax Spidering
#### Download ZAP History as testfire.csv

##### Filter records,  save records for demo.testfire.net into altoroj_history.csv
```
python3 - <<'PY'
import csv
import urllib.parse as u

with open("testfire.csv", newline="") as infile, \
     open("altoroj_history.csv", "w", newline="") as outfile:

    reader = csv.DictReader(infile)
    writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)

    writer.writeheader()

    for row in reader:
        hostname = u.urlsplit(row["URL"]).hostname

        if hostname == "demo.testfire.net":
            writer.writerow(row)

print("Created altoroj_history.csv")
PY
```

##### Filter records and save unique records in altoroj_unique.csv
```
python3 - <<'PY'
import csv

seen = set()

with open("altoroj_history.csv", newline="") as infile, \
     open("altoroj_unique.csv", "w", newline="") as outfile:

    reader = csv.DictReader(infile)
    writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)
    writer.writeheader()

    for row in reader:
        key = (row["Method"], row["URL"], row["Code"])
        if key not in seen:
            seen.add(key)
            writer.writerow(row)

print(f"Unique requests: {len(seen)}")
PY
```

##### separate active records and 404 records into altoroj_active.csv and altoroj_404.csv
```
python3 - <<'PY'
import csv

with open("altoroj_unique.csv", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = reader.fieldnames

for filename, selected in [
    ("altoroj_active.csv", [r for r in rows if r["Code"] != "404"]),
    ("altoroj_404.csv", [r for r in rows if r["Code"] == "404"])
]:
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(selected)

    print(f"{filename}: {len(selected)} records")
PY
```

#### separate records according to methods (GET, POST, DELETE, PUT, etc) 

```
python3 - <<'PY'
import csv

with open("altoroj_unique.csv", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    fields = reader.fieldnames

for filename, selected in [
    ("altoroj_get.csv", [r for r in rows if r["Method"] == "GET"]),
    ("altoroj_post.csv", [r for r in rows if r["Method"] == "POST"])
]:
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(selected)

    print(f"{filename}: {len(selected)} records")
PY
```


#### Altoroj Application Modules
![AltoroJ Application Mapping](./images/Altoro_Mutual_Application_Mapping.drawio.png)

## Enumeration & Fuzzing



## Authentication & Authorization



## Input Validation & Injection



## Business Logic & Workflow



## Validation & Reporting


