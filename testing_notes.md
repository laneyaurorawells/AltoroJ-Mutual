
# AltoroJ-Mutual

## Testing Notes

### Phase 1: Reconnaissance

<ol type="A">

#### <li>WHOIS Lookup</li>

**Target:** `demo.testfire.net`

**Command:**
```bash
whois demo.testfire.net
```

**Key Findings:**
- TLD: `.net`
- WHOIS Registry: VeriSign Global Registry Services
- Result: `No match for domain "DEMO.TESTFIRE.NET".`

**Conclusion:**

No WHOIS registration record was found for the subdomain
`demo.testfire.net`. WHOIS registration information is
typically maintained for registered domains such as
`testfire.net`, rather than individual subdomains.


#### <li>DNS Enumeration</li>

**Target:** `demo.testfire.net`

**Commands:**

```bash
dig demo.testfire.net A
dig demo.testfire.net AAAA
dig demo.testfire.net SOA
dig demo.testfire.net NS
dig demo.testfire.net MX
```

**Key Findings:**

| Record | Result |
|---|---|
| A | 65.61.137.117 |
| AAAA | No record found |
| SOA | Parent domain: testfire.net (asia3.akam.net) |
| NS | No subdomain-specific record found |
| MX | No record found |

**Conclusion:**

The target resolves to IPv4 address `65.61.137.117`.
No AAAA, NS, or MX records were returned for the target.
The DNS response references the parent domain's SOA record.


#### <li>Subdomain Enumeration</li>

**Target Domain:** `testfire.net`

**Tool:** Subfinder

**Command:**

```bash
subfinder -d testfire.net -silent
```

**Results:**

```text
mcdss2.testfire.net
www.demo.testfire.net
localhost.testfire.net
msu-swu.testfire.net
mydbsoi-inv.testfire.net
myaksclust-myresourcegroup-dfd7fe-3e803225.testfire.net
lotmt2qcakb2z4os.testfire.net
tv.testfire.net
partners.testfire.net
mystifying-banach.testfire.net
demo2.testfire.net
evil.testfire.net
demo-analytics.testfire.net
myinvestmentportfolio.testfire.net
mypcazure.testfire.net
my-store.testfire.net
slb1.testfire.net
www.altoro.testfire.net
mysotidev.testfire.net
www.testfire.net
social.testfire.net
altoroc.testfire.net
mypay.testfire.net
myspectra--rg-myspectra-ofc-0e8a82-804da6d1.testfire.net
m.testfire.net
altoro.testfire.net
ma-all-automation44-alb.testfire.net
mvaas.testfire.net
mypbm.testfire.net
mylci.testfire.net
tienda.testfire.net
localhost9.testfire.net
demo-analyticsk.testfire.net
demo.testfire.net
ftp.testfire.net
```

**Key Findings:**

- Total discovered: 35 candidate subdomains.
- Primary testing target: `demo.testfire.net`.
- Other discovered subdomains have not yet been validated.

**Conclusion:**

Passive subdomain enumeration identified 35 candidate
subdomains associated with `testfire.net`.

DNS resolution, service availability, and authorization
scope have not been established for all discovered hosts.


#### <li>DNS Zone Transfer (AXFR)</li>

**Target Zone:** `testfire.net`

**Command:**

```bash
for ns in eur2 eur5 usc3 usw2 asia3 ns1-206 usc2 ns1-99; do
    echo "=== $ns.akam.net ==="
    dig AXFR testfire.net @"$ns.akam.net" +time=5 +tries=1
done
```

**Results:**

| Name Server | AXFR Result |
|---|---|
| eur2.akam.net | Transfer failed |
| eur5.akam.net | Transfer failed |
| usc3.akam.net | Transfer failed |
| usw2.akam.net | Transfer failed |
| asia3.akam.net | Transfer failed |
| ns1-206.akam.net | Transfer failed |
| usc2.akam.net | Transfer failed |
| ns1-99.akam.net | Transfer failed |

**Conclusion:**

AXFR attempts against all eight authoritative name servers
were unsuccessful. No DNS zone data was retrieved.


#### <li>Virtual Host Enumeration</li>

**Target IP:** `65.61.137.117`

**Method:** Reverse IP Lookup and HTTP Host Header Testing

**Reverse IP Results:**

| Domain | Last Resolved |
|---|---|
| aloudflare.net | 2024-11-25 |
| altoromutual.com | 2025-02-27 |
| meishangshop.com | 2026-03-05 |
| mly1166.com | 2026-10-20 |
| testfire.net | 2026-11-12 |
| willy-server.com | 2024-06-19 |
| willy2.com | 2026-10-20 |

**Commands:**

```bash
curl -i -H "Host: willy2.com" http://65.61.137.117/
curl -i -H "Host: mly1166.com" http://65.61.137.117/
curl -i -H "Host: meishangshop.com" http://65.61.137.117/
```

**Results:**

| Host Header | Status | Server | Page Title |
|---|---|---|---|
| willy2.com | 200 OK | Apache-Coyote/1.1 | Altoro Mutual |
| mly1166.com | 200 OK | Apache-Coyote/1.1 | Altoro Mutual |
| meishangshop.com | 200 OK | Apache-Coyote/1.1 | Altoro Mutual |

**Conclusion:**

Reverse IP lookup identified seven historically associated
domains.

HTTP Host Header testing was performed against three
candidate domains. All three requests returned HTTP 200
and the Altoro Mutual homepage.

No distinct virtual host was identified during these tests.
The results are consistent with possible default virtual
host behavior.


#### <li>Certificate Transparency (CT) Logs</li>

**Target Domain:** `testfire.net`

**Source:** crt.sh

**Command:**

```bash
curl -s "https://crt.sh/?q=%25.testfire.net&output=json" \
  | jq -r '.[].name_value' \
  | sort -u
```

**Results:**

```text
demo.testfire.net
```

**Key Findings:**

- One unique domain was identified from the CT log query.
- The identified domain matches the primary testing target.
- No additional subdomains were discovered through this query.

**Conclusion:**

Certificate Transparency log enumeration identified
`demo.testfire.net`.

No additional subdomains were discovered through crt.sh.
This does not rule out the existence of other subdomains.


#### <li>Host and Service Fingerprinting</li>

**Target:** `demo.testfire.net`  
**Target IP:** `65.61.137.117`  
**Tool:** Nmap 7.993

**Command:**

```bash
sudo nmap 65.61.137.117 -sV -O
```

**Results:**

```text
Host is up (0.043s latency).

Not shown:
577 filtered tcp ports (host-unreach)
420 filtered tcp ports (no-response)

PORT     STATE  SERVICE    VERSION
80/tcp   open   http       Apache Tomcat/Coyote JSP engine 1.1
443/tcp  open   ssl/https  Apache-Coyote/1.1
8080/tcp open   http       Apache Tomcat/Coyote JSP engine 1.1

Warning: OSScan results may be unreliable because
we could not find at least 1 open and 1 closed port.

OS fingerprint not ideal because:
Missing a closed TCP port so results incomplete.

No OS matches for host.

Nmap done: 1 IP address (1 host up)
scanned in 17.75 seconds.
```

**Manual Verification:**

| Port | Protocol | Application |
|---|---|---|
| 80 | HTTP | Altoro Mutual |
| 443 | HTTPS | Altoro Mutual |
| 8080 | HTTP | Altoro Mutual |

**Key Findings:**

- Three open TCP ports were identified: 80, 443, and 8080.
- All three ports serve the Altoro Mutual application.
- Service fingerprinting indicates Apache Tomcat/Coyote.
- JSP endpoints and JSESSIONID cookies support the identification of a Java-based web application.
- The exact Tomcat version was not identified.
- OS fingerprinting was inconclusive because no closed TCP port was identified.

**Security Implications:**

- The application is accessible through multiple HTTP(S) entry points.
- HTTP ports 80 and 8080 may expose sensitive traffic if HTTPS is not enforced.
- Authentication and session security across these entry points should be evaluated during Phase 4.

**Conclusion:**

The target host exposes the Altoro Mutual application
on TCP ports 80, 443, and 8080.

The application appears to use a Java Servlet/JSP
technology stack, likely hosted on Apache Tomcat.

The underlying operating system and exact Tomcat
version could not be determined.


#### <li>Web Application Firewall (WAF) Detection</li>

**Target:** `https://demo.testfire.net`

**Tool:** WAFW00F v2.4.2

**Command:**

```bash
wafw00f demo.testfire.net
```

**Results:**

```text
[*] Checking https://demo.testfire.net

[+] Generic Detection results:

[-] No WAF detected by the generic detection

[~] Number of requests: 7
```

**Key Findings:**

- No WAF was identified by WAFW00F.
- The tool performed 7 HTTP requests.
- The result does not conclusively prove that no WAF exists.

**Security Implications:**

No identifiable WAF protection was observed during
this test.

Input validation and injection vulnerabilities will
be evaluated during Phase 5.

**Conclusion:**

WAFW00F did not detect a recognizable Web Application
Firewall protecting demo.testfire.net.


#### <li>HTTPS Certificate and Response Header Inspection</li>

**Target:** `demo.testfire.net`

**Commands:**

```bash
curl -I https://65.61.137.117:443/
curl -k -I https://65.61.137.117:443/
curl -I https://demo.testfire.net/

echo | openssl s_client \
  -connect demo.testfire.net:443 \
  -servername demo.testfire.net 2>/dev/null \
  | openssl x509 -noout -subject -issuer -dates
```

**TLS Certificate Results:**

```text
subject=CN=demo.testfire.net

issuer=C=GB, ST=Greater Manchester,
L=Salford, O=Sectigo Limited,
CN=Sectigo RSA Domain Validation Secure Server CA

notBefore=May 21 00:00:00 2025 GMT
notAfter=Jun 21 23:59:59 2026 GMT
```

**HTTP Response Headers:**

```http
HTTP/1.1 200 OK
Server: Apache-Coyote/1.1
Set-Cookie: JSESSIONID=...; Path=/; Secure; HttpOnly
Content-Type: text/html;charset=ISO-8859-1
Transfer-Encoding: chunked
```

**Key Findings:**

- The TLS certificate expired on June 21, 2026.
- The certificate subject matches demo.testfire.net.
- curl rejected the HTTPS connection due to certificate expiration.
- HTTP 200 was returned when certificate validation was bypassed.
- The server identifies itself as Apache-Coyote/1.1.
- The observed JSESSIONID cookie includes Secure and HttpOnly attributes.

**Security Finding: Expired TLS Certificate**

The HTTPS server presents an expired TLS certificate
for demo.testfire.net.

This causes certificate validation failures in clients
that enforce TLS certificate validity.

**Security Impact:**

- HTTPS clients may reject the connection.
- Users may encounter certificate security warnings.
- Users who bypass these warnings lose normal certificate
  authentication protections, increasing MITM risk.

**Recommendation:**

Renew and deploy a valid TLS certificate for
demo.testfire.net and verify the certificate chain.

**Conclusion:**

An expired TLS certificate was confirmed.

Response headers also indicate Apache-Coyote and
Java session management using JSESSIONID.


</ol>


---

### Phase 2: Application Mapping

<ol type="A">

#### <li>Manually go over all the functions on the website</li>

#### <li>Use ZAP Spidering</li>

#### <li>Use ZAP AJAX Spidering</li>
#### <li>Download ZAP History as testfire.csv</li>

#### <li>Filter records into altoroj_history.csv</li>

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

#### <li>Filter records and save unique records in altoroj_unique.csv</li>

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

#### <li>separate active records and 404 records into altoroj_active.csv and altoroj_404.csv</li>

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

<li>separate records according to methods (GET, POST, DELETE, PUT, etc) </li>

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

#### <li>Altoroj Application Modules </li>

![AltoroJ Application Mapping](./images/Altoro_Mutual_Application_Mapping.drawio.png)

#### <li>User Roles</li>


| Role ID | Role Name | Description |
|---------|-----------|-------------|
| 1 | Unauthenticated User | Can access public pages and functions |
| 2 | Authenticated User | Can access My Account and authorized banking functions |
| 3 | Administrator | Can access authorized administrative functions |


#### <li>Group API endpoints by Modules and save the results in altoroj_by_modules.csv </li>


</ol>


---

### Phase 3: Enumeration & Fuzzing

<ol type="A">

#### <li>Authenticated Crawling - Perform ZAP Spider and AJAX Spider on Altoro Mutual using the configured Context and admin user.</li>

#### <li>Run ZAP Forced Browse Site to discover additional directories, files, and endpoints.</li>

#### <li>JavaScript Discovery - Burp Suite</li>

Used Burp Suite's Find Scripts functionality to identify JavaScript code embedded in HTML/JSP responses.

![alt text](./images/image.png)

#### <li>Analyze Javascript using LinkFinder</li>

```
(.venv) shanshan@Shans-MacBook-Pro LinkFinder % python linkfinder.py -i 'altoroj_mutual/JS_scripts_found_by_burp' -o cli
util/serverStatusCheckService.jsp?HostName=
properties.json
```

#### <li>Analyze HTML to enumerate Endpoints, run extract_endpoints.py </li>
1. Export Burp Site Map
2. Decode HTTP Responses
3. Parse HTML
4. Extract and Deduplicate Endpoints
5. Compare with Burp Site Map
6. Validate Candidate Endpoints

Burp Crawling → Export XML → Base64 Decode → BeautifulSoup HTML Parsing → Endpoint Extraction → Deduplication → Compare with Burp → Endpoint Validation → Fuzzing

```
(.venv) shanshan@Mac altoroj-mutual % python extract_endpoints.py 
Processed 60 Burp records
Extracted 35 endpoint/method combinations
Saved results to html_endpoints.csv

(.venv) shanshan@Mac altoroj-mutual % grep -c 'Candidate - Verify' html_endpoints.csv 
13

(.venv) shanshan@Mac altoroj-mutual % cat html_endpoints.csv| wc -l
36
```
</ol >

### Phase 4: Authentication & Authorization

### Phase 5: Input Validation & Injection

### Phase 6: Business Logic & Workflow

### Phase 7: Validation & Reporting



