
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

#### <li>separate active records and 404 records into <span style="color: green;"><b>altoroj_active.csv and altoroj_404.csv</b></span></li>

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


#### <li>Testing Accounts Provided by Altoroj</li>
| Username | Password | Description |
|---------|-----------|-------------|
|jsmith | demo1234 | Normal User |
|admin | admin | Admin User |
|sspeed | demo1234 |Normal User |
|tuser | tuser |Normal User |


#### <li>Group API endpoints by Modules and save the results in altoroj_by_modules.csv </li>


</ol>

<!-- results are saved in altoroj_active.csv   -->

---

### Phase 3: Enumeration & Fuzzing

<ol type="A">

#### <li> Directory & File Enumeration / Fuzzing</li>

| Method | Tool | Purpose |
|---|---|---|
| Crawling / Spidering | ZAP, Burp Suite | Discover accessible pages, links, and endpoints |
| Forced Browsing | OWASP ZAP | Discover hidden directories and files using wordlists |
| HTML / JavaScript Analysis | Manual | Identify additional endpoints and APIs from source code |

<ol type="1">

##### <li> Authenticated Crawling - Perform ZAP Spider and AJAX Spider on Altoroj Mutual using the configured Context and admin user. </li>

##### <li> Run ZAP Forced Browse Site to discover additional directories, files, and endpoints.</li>
Do 2.E, 2.F, 2.G, 2.H again and save results in <span style="color: green;"><b>altoroj_active.csv and altoroj_404.csv</b></span>

##### <li>Analyze JavaSCript & HTML</li>

<ol type="i">

<li> JavaScript Discovery - Burp Suite </li>
    Used Burp Suite's Find Scripts functionality to identify JavaScript code embedded in HTML/JSP responses.

![alt text](./images/image.png)

<li> Analyze Javascript using LinkFinder and save the results in <span style="color: green;"><b>phase3_directory_fuzzing.csv</b></span></li>

```
(.venv) shanshan@Shans-MacBook-Pro LinkFinder % python linkfinder.py -i 'altoroj_mutual/JS_scripts_found_by_burp' -o cli
util/serverStatusCheckService.jsp?HostName=
properties.json
```

<li> Analyze HTML to enumerate Endpoints, run extract_endpoints.py </li>
<ol type="a">
    <li> Export Burp Site Map</li>
    <li> Decode HTTP Responses</li>
    <li> Parse HTML</li>
    <li> Extract and Deduplicate Endpoints</li>
    <li> Compare with Burp Site Map</li>
    <li> Validate Candidate Endpoints, Save results in <span style="color: green;"><b>backup/html_endpoints_checked.csv</b></span></li>
</ol>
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

</ol>
</ol>

<!--  -->

#### <li> Endpoint Enumeration & Fuzzing</li>
<ol type="1">

##### <li>Directory Fuzzing & Enumeration</li>
![alt text](./images/directory_fuzzing.png)

##### <li>Root Directory Fuzzing & Enumeration</li>
![alt text](./images/root_directory_fuzzing.png)

##### <li>Endpoint Naming & Extension Enumeration</li>
Review observed endpoint naming patterns and perform limited
extension-based enumeration where applicable.

| Group	| Examples	| Strategy|
|---|---|---|
|JSP Pages	| /bank/transfer.jsp, /bank/customize.jsp	| JSP extension fuzzing |
| Java Servlets	| /bank/showAccount, /bank/doTransfer	| Verb + Noun combinations |
| Admin Endpoints |	/admin/admin.jsp |	Admin-related names |
| API Endpoints	| Swagger documented paths	| API naming conventions |

|Candidate JSP pages|
|---|
|/bank/checking.jsp|
|/bank/savingsAccount.jsp|
|/bank/checkingAccount.jsp|
|/bank/accountDetails.jsp|
|/bank/accountSummary.jsp|
|/bank/accountHistory.jsp|
|/bank/balance.jsp|
|/bank/statement.jsp|
|/bank/statements.jsp|
|/bank/transactionHistory.jsp|
|/bank/transferHistory.jsp|
|/bank/fundsTransfer.jsp|
|/bank/payment.jsp|
|/bank/payments.jsp|
|/bank/billPay.jsp|
|/bank/creditCard.jsp|
|/bank/creditCards.jsp|
|/bank/loan.jsp|
|/bank/loans.jsp|
|/bank/investment.jsp|
|/bank/investments.jsp|
|/bank/portfolio.jsp|
|/bank/preferences.jsp|
|/bank/security.jsp|
|/bank/userProfile.jsp|
Used Burp Intruder to fuzz the endpoints using the custom wordlist above. No additional endpoints were discovered.

|Candidate Java Servlets|
|---|
|showProfile|
|showBalance|
|showSavingsAccount|
|showTransfers|
|getAccount|
|getTransactions|
|doPayment|
|updateProfile|
|showAccountDetails|
|showAccountSummary|
|showAccountHistory|
|showTransactionHistory|
|showTransferHistory|
|showStatements|
|showPayments|
|showCreditCards|
|showLoans|
|showInvestment|
|showPortfolio|
|getAccountBalance|
|getAccountDetails|
|getAccountHistory|
|getTransactionDetails|
|getTransferDetails|
|getStatements|
|getProfile|
|doTransferFunds|
|doBillPayment|
|doDeposit|
|doWithdrawal|
|updateAccount|
|updatePassword|
|updatePreferences|
|changePassword|
|downloadStatement|

Used Burp Intruder to fuzz the endpoints using the custom wordlist above. No additional endpoints were discovered.

|Candidate Admin Endpoints|
|---|
|/admin/users.jsp|
|/admin/user.jsp|
|/admin/userManagement.jsp|
|/admin/manageUsers.jsp|
|/admin/addUser.jsp|
|/admin/editUser.jsp|
|/admin/deleteUser.jsp|
|/admin/userDetails.jsp|
|/admin/roles.jsp|
|/admin/permissions.jsp|
|/admin/accessControl.jsp|
|/admin/settings.jsp|
|/admin/config.jsp|
|/admin/configuration.jsp|
|/admin/system.jsp|
|/admin/dashboard.jsp|
|/admin/reports.jsp|
|/admin/audit.jsp|
|/admin/auditLogs.jsp|
|/admin/logs.jsp|
|/admin/activity.jsp|
|/admin/sessions.jsp|
|/admin/security.jsp|
|/admin/accounts.jsp|
|/admin/manageAccounts.jsp|
|/admin/transactions.jsp|
|/admin/manageTransactions.jsp|
|/admin/approvals.jsp|
|/admin/maintenance.jsp|
|/admin/backup.jsp|


|Candidate Swagger Docs Endpoints|
|---|
All endpoints documented in the Swagger specification were verified, with one exception:

**GET /api/feedback/{feedbackId}** — Feedback submission returned HTTP 200 OK without a feedback ID. Therefore, the feedback retrieval endpoint could not be fully verified due to the lack of a valid feedback ID.

##### <li>Endpoint Discovery & Verification</li>
<ol type="i">
    <li> Consolidate all endpoints discovered through crawling,
    fuzzing, JavaScript analysis, HTML parsing, and Swagger documentation. </li>
    <li> Deduplicate endpoints and HTTP methods. </li>
    <li> Validate discovered endpoints using Burp Repeater. </li>
    <li> Record HTTP status codes, responses, and authentication requirements. </li>
    <li> Classify endpoints as Confirmed, Not Found, or Unverified. </li>
</ol>

</ol>


#### <li> Parameter Enumeration & Fuzzing</li>
<ol type="1">
<li>Parameter Discovery & Inventory</li>
Review all endpoints identified in the previous steps, extract their parameters, and save the results to parameter_inventory.csv

```
python3 extract_parameters.py \  
  backup/altoroj_active.csv \
  backup/phase3_directory_fuzzing.csv \
  backup/html_endpoints_checked.csv \
  --swagger backup/swagger_properties.json
```

<li>Hidden Parameter Discovery</li>
<ol type="i">
<li>Dynamic Pages</li>
<li>High-Risk Business Functions</li>
<li>POST Form Endpoints</li>
<li>REST APIs</li>
</ol>

|Priority	| Endpoint Type|	Example Endpoints |
|---|---|---|
|P1 — High	| Sensitive Operations & High-Risk Functions | /bank/doTransfer、/doLogin、/api/admin/addUser、/util/serverStatusCheckService.jsp |
|P2 — Medium| Business Data Queries	| /bank/showAccount、/bank/showTransactions、/bank/queryxpath.jsp |
|P3 — Low	| General Dynamic Pages	| /index.jsp、/bank/customize.jsp |

| Endpoints | Param Miner Results| 
|---|---|
| /altoromutual/bank/doTransfer | Not Found |
| /altoromutual/bank/showAccount | Not Found | 

Do parameter fuzzing using command ffuf, no additional parameter identified
```
ffuf -u 'http://127.0.0.1:8082/altoromutual/bank/showAccount?listAccounts=FUZZ' \
-w ~/workspace/SecLists/Discovery/Web-Content/burp-parameter-names.txt -b 'JSESSIONID=89D56D1E175A201D10CC0DFB3F2F6E1A' -mc all -t 5
```

<li>Parameter Presence Fuzzing</li>

| Endpoints | Parameter Presence Fuzzing Results| 
|---|---|
| /altoromutual/bank/doTransfer | transfer is optional|
| /altoromutual/bank/doTransfer | Removing the fromAccount parameter resulted in an application-level error: "Originating account is invalid" |
| /altoromutual/bank/doTransfer | Empty transferAmount resulted in an application-level error: "Originating account is invalid" |
| /altoromutual/bank/doTransfer | When either transferAmount or toAccount is missing, the application returns HTTP 500 (Internal Server Error) |
| /altoromutual/bank/doTransfer | When either transferAmount or toAccount is empty, the application returns HTTP 500 with a NumberFormatException and exposes a detailed Java stack trace.|
| /altoromutual/bank/doTransfer | When duplicate fromAccount, toAccount, or transferAmount parameters are supplied, the application accepts the request and appears to use the first value (First Value Wins). |
| /altoromutual/bank/doTransfer | When a non-numeric value is supplied, fromAccount is rejected with an application-level error (HTTP 200), while toAccount and transferAmount trigger HTTP 500 errors with detailed Java stack traces. |
|---|---|
| /altoromutual/bank/showAccount | When listAccounts is empty, the application returns HTTP 500 with a NullPointerException and exposes a detailed Java stack trace.|
| /altoromutual/bank/showAccount | When duplicate listAccounts parameters are supplied, the application accepts the request and appears to use the first value (First Value Wins). |
| /altoromutual/bank/showAccount | When a non-numeric value is supplied for the listAccounts parameter, the application rejects the input and returns HTTP 500 with a NumberFormatException, exposing a detailed Java stack trace.|


<li>Parameter Value & Type Fuzzing</li>

| Endpoints | Parameter Value & Type Fuzzing Results| 
|---|---|
| /altoromutual/bank/doTransfer | When fromAccount has invalid type or value, the application returns an application-level error "Originating account is invalid" |
| /altoromutual/bank/doTransfer | When toAccount is invalid integer value, the application returns an application level error "ERROR: Destination account is invalid" |
| /altoromutual/bank/doTransfer | When toAccount is invalid type, the application returns HTTP 500 with a NumberFormatException and exposes a detailed Java stack trace |
| /altoromutual/bank/doTransfer | When transferAmount has negative numeric value, the application returns an application-level error "ERROR: Transfer amount is invalid" |
| /altoromutual/bank/doTransfer | When transferAmount has negative type, the application returns HTTP 500 with a NumberFormatException and exposes a detailed Java stack trace |
| /altoromutual/bank/doTransfer | When transferAmount is more than account balance, the application returns HTTP 500 with a NumberFormatException and exposes a detailed Java stack trace |
| /altoromutual/bank/doTransfer | When transferAmount is -Infinity, the application returns an application level error "200	Transfer amount is invalid" |
| /altoromutual/bank/doTransfer | When transferAmount is 1e309, the application returns an application level error	"Transaction failed" |
| /altoromutual/bank/doTransfer | When transferAmount is Infinit,	the application returns HTTP 500 with a JSP NullPointerException |
| /altoromutual/bank/doTransfer | When transferAmount is 1e10, the application returns HTTP 500 with a 	JSP NullPointerException |
| /altoromutual/bank/doTransfer | When an invalid value or unexpected data type is supplied for the transfer parameter, the application still processes the transfer successfully. |
|---|---|
|/altoromutual/bank/showAccount | Numeric fuzzing of listAccounts triggered HTTP 500 with NumberFormatException and NullPointerException.|
|/altoromutual/bank/showAccount | String fuzzing triggered HTTP 400 with verbose stack traces for Unicode inputs and HTTP 500 with NumberFormatException or NullPointerException for other inputs.|
|/altoromutual/bank/showAccount | Encoding fuzzing triggered HTTP 302 for malformed percent-encoding, HTTP 400 for Unicode inputs, and HTTP 500 with NumberFormatException or NullPointerException for the remaining payloads.|
|/altoromutual/bank/showAccount | Encoding fuzzing returned HTTP 302 for %ZZ, %GG, %2, and %, HTTP 400 for Unicode inputs, and HTTP 500 with NumberFormatException or NullPointerException for all remaining payloads.|
| /altoromutual/bank/showAccount | Length Boundary fuzzing returned HTTP 302 for %ZZ, %GG, %2, and %, HTTP 400 for Unicode inputs, and HTTP 500 with NumberFormatException or NullPointerException for all remaining payloads.|


<li>Result Verification & Documentation</li>
</ol>

#### <li> HTTP Method Enumeration / Fuzzing </li>

| Endpoints | HTTP Method Enumeration & Fuzzing Results| 
|---|---|
| /altoromutual/bank/doTransfer | GET is supported, Potential vulnerability chaining opportunity: State-changing GET requests may facilitate CSRF attacks against the fund transfer functionality. |
| /altoromutual/bank/doTransfer | The endpoint accepts HEAD requests and returns HTTP 200 without a response body; whether the fund transfer is actually executed remains unverified. |
| /altoromutual/bank/showAccount | The endpoint functionally supports GET requests. POST requests are accepted but return an empty response body. No account retrieval functionality was observed via POST. |


#### <li> Data Format Enumeration / Fuzzing</li>

| Endpoints | Data Format Enumeration / Fuzzing Results| 
|---|---|
| /altoromutual/bank/doTransfer | When the request body is submitted in JSON format (application/json), the application returns HTTP 500 with a NumberFormatException, exposing detailed Java stack traces. |
| /altoromutual/bank/doTransfer | When the request body is submitted in Multipart Form format, the application returns HTTP 500 with a NumberFormatException, exposing detailed Java stack traces. |
| /altoromutual/bank/doTransfer | When the Content-Type is changed to text/plain while retaining the URL-encoded request body, the application returns HTTP 500 with a NumberFormatException, exposing detailed Java stack traces. |
| /altoromutual/bank/doTransfer | When the Content-Type header is missing, empty, or invalid, the application returns HTTP 500 with a NumberFormatException, exposing detailed Java stack traces.|
| /altoromutual/bank/doTransfer | The endpoint handles uppercase and mixed-case variations of application/x-www-form-urlencoded consistently, returning HTTP 200 and reporting successful fund transfers. |


| Charset	| HTTP Status	| Application Behavior |
|---|---|---|
| UTF-8	| 200	| Transfer success reported |
| ISO-8859-1	| 200	| Transfer success reported |
| US-ASCII	| 200	| Transfer success reported |
| UTF-16	| 500	| NumberFormatException |


|Test Case	|Charset	|HTTP Status	|Application Behavior|
|---|---|---|---|
|Unknown Charset	|charset=invalid	|200	|Transfer success reported|
|Empty Charset	|charset=	|200	|Transfer success reported|
|Numeric Charset	|charset=123	|200	|Transfer success reported|
|Missing Charset Value	|charset	|200	|Transfer success reported|

|First Content-Type	|Second Content-Type	|HTTP Status	|Result|
|Form URL-encoded	|Form URL-encoded	|200	|Transfer success reported|
|Form URL-encoded	|JSON	|200	|Transfer success reported|
|JSON	| Form URL-encoded|	500	|NumberFormatException|

<b>Notes</b>
The endpoint appears to support only application/x-www-form-urlencoded for POST body parameter parsing. All tested alternative content types (application/json, multipart/form-data, text/plain, and application/xml) trigger HTTP 500 errors with a NumberFormatException, exposing detailed Java stack traces.

</ol >

### Phase 4: Authentication & Authorization

#### 4.1 Application-Level Testing

<ol type="A">

##### <li>Session Management</li>

| Testing Category	| Preferred Approach |
| Session Token Analysis | 	Black-box | 
| Cookie Security Attributes | 	Black-box | 
| Session Fixation	| Black-box | 
| Session Validation | Black-box | 
| Session Token Exposure | 	Hybrid | 
| Session Timeout	| Hybrid| 
| Logout Invalidation	| Black-box| 
| Concurrent Sessions	| Black-box| 
| Session Invalidation after Password Change	| Black-box| | 
| Session Puzzling	| Code Review + Dynamic Validation| 

<ol type="a">

###### <li>Session Token Structure Analysis</li>

| Testing Item | Observation |
| --- | --- |
| Token Length | 32 characters |
| Character Set | Hexadecimal (0–9, A–F) |
| Token Format | Hexadecimal string |
| Common Prefix | None observed |
| Common Suffix | None observed |
| Fixed Pattern | None observed |
| Sensitive Information Disclosure | No identifiable username, user ID, timestamp, or other sensitive information observed |
| Theoretical Maximum Entropy | 128 bits (32 × 4) |


###### <li>Cookie Security Attributes</li>

| Endpoint | Attribute | JSESSIONID | AltoroAccounts |
| --- | --- | --- | --- |
|POST /altoromutual/doLogin| HttpOnly | Present | Missing |
|POST /altoromutual/doLogin| Secure | Missing | Missing |
|POST /altoromutual/doLogin| SameSite | Not explicitly set | Not explicitly set |
|POST /altoromutual/doLogin| Domain | Not set (Host-only) | Not set (Host-only) |
|POST /altoromutual/doLogin| Path | /altoromutual | Default (/altoromutual) |
|POST /altoromutual/doLogin| Expires | Not set | Not set |
|POST /altoromutual/doLogin| Max-Age | Not set | Not set |

###### <li>Session Validation</li>

**Testing Objective:** Verify that the server properly validates session tokens and grants access to protected resources only when a valid and authenticated session is present.

**Endpoint:** POST /altoromutual/bank/doTransfer

**Session Token:** JSESSIONID

| Test Case | Expected Result | Actual Result | Status |
| --- | --- | --- | --- |
| Valid Authenticated Session Token | Access Granted | HTTP 200. Fund transfer completed successfully. | Pass |
| Invalid Session Token | Access Denied | HTTP 302 redirect to the login page. A new unauthenticated JSESSIONID is issued. | Pass |
| Empty Session Token | Access Denied | HTTP 302 redirect to the login page. A new unauthenticated JSESSIONID is issued. | Pass |
| Missing Session Token | Access Denied | HTTP 302 redirect to the login page. A new unauthenticated JSESSIONID is issued. | Pass |
| Unauthenticated Session Token | Access Denied | HTTP 302 redirect to the login page. The existing unauthenticated JSESSIONID is retained. | Pass |

**Additional Cookie Validation:** AltoroAccounts

**Precondition:** A valid authenticated JSESSIONID is present.

| Test Case | Actual Result |
| --- | --- |
| Valid AltoroAccounts Cookie | HTTP 200. Fund transfer reported as successful. |
| Invalid AltoroAccounts Cookie | HTTP 200. Fund transfer reported as successful. |
| Empty AltoroAccounts Cookie | HTTP 200. Fund transfer reported as successful. |
| Missing AltoroAccounts Cookie | HTTP 200. Fund transfer reported as successful. |

**Observation:** The endpoint does not require a valid AltoroAccounts cookie to process fund transfer requests.

###### <li>Session Token Exposure</li>

| Test Case | Description | Actual Result |
| --- | --- | --- |
| Token in Browser Storage | Inspected Local Storage, Session Storage, IndexedDB, Cache Storage, and Cookies using Browser DevTools. JSESSIONID was stored only in an HttpOnly cookie. No unnecessary session token exposure was observed. | Pass |

###### <li>Session Timeout</li>

**Idle Timeout Configuration:** 30 minutes (Tomcat global web.xml).

**Absolute Timeout Configuration:** Not identified.

| Test Case | Expected Result | Actual Result | Status |
| --- | --- | --- | --- |
| Idle Timeout | Session expires after 30 minutes of inactivity | Session expiration after 30 minutes of inactivity was verified. | Pass |
| Absolute Timeout | Session expires after the maximum allowed session lifetime, regardless of user activity | Not tested. | Not Tested |

###### <li>Logout Invalidation Testing</li>

| Test Case | Testing Steps | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- |
| Same-User Re-authentication | Logout → Re-login with the same account | Old token invalid | Old token becomes valid again | Fail |
| Re-authentication with New Token | Logout → Generate a new token → Re-login | Old token invalid; new token valid | Both old and new tokens are valid | Fail |
| Cross-User Re-authentication | Logout → Login with a different account | Old token invalid | Old token remains unchanged and becomes valid again | Fail |


###### <li>Concurrent Session Testing</li>
| Test Case	| Actual Result	| Status |
| --- | --- | --- | 
| Single Session (Baseline)	| Single session works normally.	| Pass |
| Multiple Concurrent Sessions	| Three independent sessions are simultaneously valid for the same user.| Observed |
| Concurrent Session Limit	| At least three concurrent sessions are allowed. |	Partially Tested |
| New Login Impact	| New login does not invalidate existing sessions.	| Observed |
| Logout Impact	| Logging out from Firefox does not invalidate Chrome or Safari sessions. |	Observed |

<b>Conclusion</b>: AltoroJ allows multiple concurrent authenticated sessions for the same user account. Each browser receives a unique JSESSIONID. New logins do not invalidate existing sessions. Logging out from one browser does not invalidate sessions in other browsers. The maximum concurrent session limit has not been determined.


###### <li>Session Management Security Testing Results</li>

| Test Case | Application Behavior |
|---|---|
| Session Token Analysis | Burp Sequencer analysis of 5,001 JSESSIONID tokens indicates excellent randomness, with an estimated effective entropy of 103 bits at a 1% significance level and good statistical reliability. No evidence of weak session token randomness was identified. |
| Session Fixation | JSESSIONID remains unchanged before and after login, and regains authenticated access after logout and re-login, indicating missing session ID rotation and potential session fixation risk. |


</ol>
</ol>

#### 4.2 Endpoint-Level Testing


##### Authentication Enforcement

Endpoint-Level Authentication Testing Matrix

| Endpoint | HTTP Method | Valid | Missing | Empty | Invalid | Unauthenticated |
| --- | --- | --- | --- | --- | --- | --- |
| showAccount | GET | | | | | |
| doTransfer | POST | | | | | |
| changePassword | | | | | | |
| Admin Functions | | | | | | |

**Legend:** Pass / Fail / N/A / Not Tested


| Endpoint | Test Case | Application Behavior |
|---|---|---|
| /altoromutual/bank/doTransfer | Remove AltoroAccounts Cookie | Transfer success reported |
| /altoromutual/bank/doTransfer | Remove JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/doTransfer | Empty AltoroAccounts Cookie | Transfer success reported |
| /altoromutual/bank/doTransfer | Empty JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/doTransfer | Invalid AltoroAccounts Cookie | Transfer success reported |
| /altoromutual/bank/doTransfer | Invalid JSESSIONID Cookie | 302 redirect to login.jsp |
|---|---|---|
| /altoromutual/bank/showAccount | Remove AltoroAccounts Cookie | Successfully show account |
| /altoromutual/bank/showAccount | Remove JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/showAccount | Empty AltoroAccounts Cookie | Successfully show account |
| /altoromutual/bank/showAccount | Empty JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/showAccount | Invalid AltoroAccounts Cookie | Successfully show account |
| /altoromutual/bank/showAccount | Invalid JSESSIONID Cookie | 302 redirect to login.jsp |
|---|---|---|

##### Authorization Enforcement

| Username| Role | Bank Accounts | Available Balances |
|---|---|---|
| JSmith | Normal | 800002 | $100000000000000050000.00 |
| JSmith | Normal | 800003 | $199999999999999970000.00 |

| sspeed | Normal | 800006 | $59302.00 |
| sspeed | Normal | 800007 | $150.00 |

| Admin | Admin | 800000 | $49432783.61 |
| Admin | Admin | 800001 | $3056420.44 |

<ol type="A">
<li>/altoromutual/bank/doTransfer</li>

| Authorization Testing Test Case | Application Behavior |
|---|---|
| /altoromutual/bank/doTransfer | Transfer money from jsmith's account (800002) to jsmith's'account (800003)，transfer success reported |
| /altoromutual/bank/doTransfer | Transfer money from admin account (800000) to jsmith's'account (800003)，return 200 and application-level ERROR: Originating account is invalid |
| /altoromutual/bank/doTransfer | Transfer money from jsmith's'account (800003) to admin account (800000)，transfer success reported |
| /altoromutual/bank/doTransfer | Transfer money from admin's'account (800000) to sspeed account (800006)，return 200 and application-level ERROR: Originating account is invalid |

| /altoromutual/bank/doTransfer | <span style="color: red;">Add Jsmith's savings account (800002) to admin's AltoroAccounts Cookie (800000~Corporate~4.943318361E7|800001~Checking~3055820.44|800002~Savings~12004.42), then transfer money from 800002 to admin's account (800001)，transfer success reported</span> |

<li>/altoromutual/bank/showAccounts</li>
<b>Privilege Escalation Testing</b>

| Test Case	| Testing Action	| Expected Result | Actual Result | 
|---|---|---|---|
| Authorized Access	| User jsmith → Account jsmith	| Granted | Pass |
| Authorized Access	| User sspeed → Account sspeed	| Granted | Pass |
| Horizontal Privilege Escalation	| User jsmith → Account sspeed | Denied | Fail |
| Horizontal Privilege Escalation	| User sspeed → Account jsmith | Denied | Fail |
| Vertical Privilege Escalation	| User sspeed → Admin-only Account | Denied | Fail |
| Admin Access	| User Admin → Account jsmith	| Policy-dependent | Fail |

<b>Client-Side Authorization Tampering</b>

</ol>

##### CSRF Protection

### Phase 5: Input Validation & Injection
| Test Case | Application Behavior |
|---|---|
| CSRF | Confirmed |
| IDOR | Confirmed |
| SQLI | Not Detected  |


### Phase 6: Business Logic & Workflow

| Test Case | Application Behavior |
|---|---|
| Race Condition | Confirmed |
| Workflow Bypass | N/A - No mandatory multi-step workflow or intermediate business state identified. |


### Phase 7: Validation & Reporting



