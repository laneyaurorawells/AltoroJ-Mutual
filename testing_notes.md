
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

No WHOIS registration record was found for the subdomain `demo.testfire.net`. WHOIS registration information is
typically maintained for registered domains such as `testfire.net`, rather than individual subdomains.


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

The target resolves to IPv4 address `65.61.137.117`. No AAAA, NS, or MX records were returned for the target.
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

Passive subdomain enumeration identified 35 candidate subdomains associated with `testfire.net`.

DNS resolution, service availability, and authorization scope have not been established for all discovered hosts.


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

AXFR attempts against all eight authoritative name servers were unsuccessful. No DNS zone data was retrieved.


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

Reverse IP lookup identified seven historically associated domains.

HTTP Host Header testing was performed against three candidate domains. All three requests returned HTTP 200
and the Altoro Mutual homepage.

No distinct virtual host was identified during these tests. The results are consistent with possible default virtual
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

Certificate Transparency log enumeration identified `demo.testfire.net`.

No additional subdomains were discovered through crt.sh. This does not rule out the existence of other subdomains.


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

Warning: OSScan results may be unreliable because we could not find at least 1 open and 1 closed port.

OS fingerprint not ideal because: Missing a closed TCP port so results incomplete.

No OS matches for host.

Nmap done: 1 IP address (1 host up) scanned in 17.75 seconds.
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

The target host exposes the Altoro Mutual application on TCP ports 80, 443, and 8080.

The application appears to use a Java Servlet/JSP technology stack, likely hosted on Apache Tomcat.

The underlying operating system and exact Tomcat version could not be determined.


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

No identifiable WAF protection was observed during this test.

Input validation and injection vulnerabilities will be evaluated during Phase 5.

**Conclusion:**

WAFW00F did not detect a recognizable Web Application Firewall protecting demo.testfire.net.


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

The HTTPS server presents an expired TLS certificate for demo.testfire.net.

This causes certificate validation failures in clients that enforce TLS certificate validity.

**Security Impact:**

- HTTPS clients may reject the connection.
- Users may encounter certificate security warnings.
- Users who bypass these warnings lose normal certificate authentication protections, increasing MITM risk.

**Recommendation:**

Renew and deploy a valid TLS certificate for demo.testfire.net and verify the certificate chain.

**Conclusion:**

An expired TLS certificate was confirmed.

Response headers also indicate Apache-Coyote and Java session management using JSESSIONID.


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
<ol type="a">
<li> Passive Discovery</li>
<ol>
<li>Analyze JavaScript files</li>
<li>Analyze HTML forms and hidden fields</li>
<li>Analyze HTTP request history</li>
<li>Compare requests across different user roles</li>
<li>Compare requests across different business workflows</li>
<li>Analyze HTTP response data structures</li>
<li>Review API documentation</li>
</ol>

<li>Candidate Parameter Collection</li>
<ol>
<li>Optional parameters</li>
<li>Conditional parameters</li>
<li>Undocumented parameters</li>
<li>Parameters from related endpoints</li>
<li>Additional object properties</li>
</ol>

<li> Active Discovery</li>
<ol type="i">
<li>Manual testing using Burp Repeater</li>
<li>Application-specific parameter wordlist</li>
<li>Param Miner</li>
<li>ffuf (when appropriate)</li>
</ol>

|Priority	| Endpoint Type|	Example Endpoints |
|---|---|---|
|P1 — High	| Sensitive Operations & High-Risk Functions | /bank/doTransfer、/doLogin、/api/admin/addUser、/util/serverStatusCheckService.jsp |
|P2 — Medium| Business Data Queries	| /bank/showAccount、/bank/showTransactions、/bank/queryxpath.jsp |
|P3 — Low	| General Dynamic Pages	| /index.jsp、/bank/customize.jsp |

Use Burp Suite Param Miner or ffuf to discover hidden or undocumented parameters in previously identified endpoints.

Manually verify any candidate parameters using Burp Repeater.

| Endpoint | Testing Method | Result |
|---|---|---|
| /altoromutual/bank/doTransfer | Param Miner | No hidden parameters identified under the tested conditions. |
| /altoromutual/bank/showAccount | Param Miner | No hidden parameters identified under the tested conditions. |
| /altoromutual/doLogin | Param Miner  | No observable differences in HTTP responses were identified between baseline requests and requests containing additional parameters. No hidden parameters were identified under the tested conditions. |
| /altoromutual/sendFeedback | JSP and Servlet Source Code Review | No additional hidden parameters identified in the reviewed code. Parameters `cfile` and `submit` are present in the baseline request but are not read by the Servlet. |
| /altoromutual/bank/ccApply | JSP, Servlet, and Filter Source Code Review | No additional hidden parameters identified in the reviewed code. Parameter `Submit` is defined in the form but is not read by the Servlet. |
| /altoromutual/doSubscribe | Servlet Source Code Review | No additional hidden parameters identified. The Servlet only reads the txtEmail parameter. |
| /altoromutual/admin/addAccount | JSP, Servlet, and Filter Source Code Review | No additional hidden parameters identified in the reviewed code. |
| /altoromutual/admin/changePassword | JSP, Servlet, and Filter Source Code Review | No additional hidden parameters identified in the reviewed code. |
| /altoromutual/admin/addUser | JSP, Servlet, and Filter Source Code Review | No additional hidden parameters identified in the reviewed code. |

Do parameter fuzzing using command ffuf, no additional parameter identified
```
ffuf -u 'http://127.0.0.1:8082/altoromutual/bank/showAccount?listAccounts=800002&FUZZ=test' \
-w ~/workspace/SecLists/Discovery/Web-Content/burp-parameter-names.txt \
-b 'JSESSIONID=<VALID_TOKEN>' \
-mc all -t 5
```
</ol>

<li>Parameter Presence Fuzzing</li>

Test each parameter under four conditions: present with a valid value (baseline), missing, empty, and duplicate. Modify one parameter at a time while keeping all other parameters unchanged. Analyze server responses and application behavior to identify improper parameter handling, missing required parameter validation, and potential HTTP Parameter Pollution (HPP) issues. Manually verify anomalous behavior and document the results.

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

**Endpoint:** POST /altoromutual/bank/doTransfer

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| fromAccount | | Originating account is invalid | To Verify | First Value Wins |
| toAccount | | HTTP 500 | HTTP 500, NumberFormatException | First Value Wins |
| transferAmount | | HTTP 500 | To Verify | First Value Wins |
| transfer | | Optional | | |

**Endpoint:** GET /altoromutual/bank/showAccount

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| listAccounts | | | HTTP 500, NullPointerException | First Value Wins |

**Endpoint:** POST /altoromutual/doLogin

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| uid | 302 → main.js | 302 → login.jsp | 302 → login.jsp | First Value Wins|
| passw | 302 → main.js | 302 → login.jsp | 302 → login.jsp | First Value Wins|
| btnSubmit | 302 → main.js | 302 → main.jsp | 302 → main.jsp | No observable difference |


**Endpoint:** POST /altoromutual/sendFeedback

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| cfile | 200 Thank you | 200 Thank you | 200 Thank you | No observable difference |
| name | 200 Thank you | 200 Thank you without name | 200 Thank you  | First Value Wins |
| email_addr | 200 Thank you | 500 An Error Has Occurred null | 200 However, the email you gave is incorrect () and you will not receive a response.| First Value Wins |
| subject | 200 Thank you | 200 Thank you | 200 Thank you | No observable difference |
| comments |200 Thank you | 302 → login.jsp | 200 Thank you | No observable difference |
| submit | 200 Thank you | 200 Thank you | 200 Thank you | No observable difference |


**Endpoint:** POST /altoromutual/bank/ccApply

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| passwd | 200 Standard Acknowledgment | 500 Internal Server Error | 200 + application-level error | First Value Wins |
| Submit | 200 Standard Acknowledgment | 200 Standard Acknowledgment |200 Standard Acknowledgment | No observable difference |

**Endpoint:** POST /altoromutual/doSubscribe

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| txtEmail | 200 Thank you | 302 redirect to index.jsp | 302 redirect to index.jsp | First Value Wins |
| btnSubmit | 200 Thank you | 200 Thank you | 200 Thank you |200 Thank you |

**Endpoint:** POST /altoromutual/admin/addAccount

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| username | 302 admin.jsp | 302 admin.jsp with application-level error   |  302 admin.jsp with application-level error | First Value Wins |
| accttypes | 302 admin.jsp  | 302 admin.jsp with application-level error  |  302 admin.jsp with application-level error | First Value Wins |

**Endpoint:** POST /altoromutual/admin/changePassword

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| username  | 302 admin.jsp  | 302 admin.jsp with application-level error   | 302 admin.jsp with application-level error  | First Value Wins |
| password1 | 302 admin.jsp   | 302 admin.jsp with application-level error | 302 admin.jsp with application-level error | First Value Wins |
| password2 | 302 admin.jsp  | 302 admin.jsp with application-level error  | 302 admin.jsp with application-level error  | First Value Wins |
| change    | 302 admin.jsp   |  302 admin.jsp with application-level error  | 302 admin.jsp with application-level error  | First Value Wins |


**Endpoint:** POST /altoromutual/admin/addUser

| Parameter | Present (Baseline) | Missing | Empty | Duplicate |
|---|---|---|---|---|
| firstname  | 302 admin.jsp  | 302 admin.jsp   | 302 admin.jsp  | First Value Wins |
| lastname  | 302 admin.jsp  | 302 admin.jsp   | 302 admin.jsp   | First Value Wins |
| username  | 302 admin.jsp  | 302 admin.jsp with application-level error   | 302 admin.jsp with application-level error  | First Value Wins |
| password1 | 302 admin.jsp   | 302 admin.jsp with application-level error | 302 admin.jsp with application-level error | First Value Wins |
| password2 | 302 admin.jsp  | 302 admin.jsp with application-level error  | 302 admin.jsp with application-level error  | First Value Wins |
| add    | 302 admin.jsp   |  302 admin.jsp   | 302 admin.jsp   | First Value Wins |

<li>Parameter Value & Type Fuzzing</li>

Perform risk-based parameter value and type fuzzing based on each parameter's expected data type, format, value range, business constraints, and security sensitivity.

- Identify server-side parameter usage and validation logic.
- Select representative invalid values and boundary cases.
- Perform targeted manual testing as an initial assessment.
- Apply automated fuzzing to high-risk parameters or
  parameters exhibiting anomalous behavior.
- Fuzz one parameter at a time while keeping other
  parameters unchanged.
- Manually validate potential security issues and assess
  their actual security impact.
- Document test coverage, observations, and confirmed findings.

| Wordlist                | fromAccount | toAccount | transferAmount | transfer |
|-------------------------|:-----------:|:---------:|:--------------:|:--------:|
| numeric-fields-only.txt | ✓           | ✓         | ✓              | —        |
| monetary.txt            | —           | —         | ✓              | —        |
| boolean.txt             | —           | —         | —              | —        |
| date.txt                | —           | —         | —              | —        |
| enum.txt                | —           | —         | —              | ✓        |
| encoding.txt            | ✓           | ✓         | ✓              | ✓        |
| length-boundary.txt     | ✓           | ✓         | ✓              | ✓        |
| special-chars.txt       | ✓           | ✓         | ✓              | ✓        |
| structured-data.txt     | ✓           | ✓         | ✓              | ✓        |

**Legend:**
- ✓: Recommended for fuzzing
- —: Low priority / Not directly applicable


**Endpoint:** POST /altoromutual/bank/doTransfer

| Parameter | Fuzzing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| fromAccount | Numeric Fuzzing | numeric-fields-only.txt | 200 | Originating account is invalid |
| fromAccount | String Fuzzing | string.txt | 200 | Originating account is invalid |
| fromAccount | Special Character Fuzzing | special-chars.txt | 200 | Originating account is invalid |
| fromAccount | Structured Data Fuzzing | structured-data.txt | 200 | Originating account is invalid |
| fromAccount | Length Boundary Fuzzing | length-boundary.txt | 200 | Originating account is invalid |
| fromAccount | Boolean Fuzzing | boolean.txt | 200 | Originating account is invalid |
| fromAccount | Date Fuzzing | date.txt | 200 | Originating account is invalid |
| fromAccount | Encoding Fuzzing | encoding.txt | 200 | Originating account is invalid |
| fromAccount | Enum Fuzzing | enum.txt | 200 | Originating account is invalid |
| fromAccount | Monetary Fuzzing | monetary.txt | 200 | Originating account is invalid |
| fromAccount | Invalid Value | Invalid account number | 200 | Originating account is invalid |
| toAccount | Numeric Fuzzing | numeric-fields-only.txt (Integer values) | 200 | Destination account is invalid |
| toAccount | Numeric Fuzzing | numeric-fields-only.txt (Non-integer and invalid numeric formats) | 500 | NumberFormatException |
| toAccount | String Fuzzing | string.txt | 500 | NumberFormatException |
| toAccount | Special Character  Fuzzing | special-chars.txt | 500 | NumberFormatException |
| toAccount | Structured Data Fuzzing | structured-data.txt | 500 | NumberFormatException |
| toAccount | Length Boundary Fuzzing | length-boundary.txt | 500 | NumberFormatException |
| toAccount | Boolean Fuzzing | boolean.txt | 500 | NumberFormatException |
| toAccount | Date Fuzzing | date.txt | 500 | NumberFormatException |
| toAccount | Encoding Fuzzing | encoding.txt | 500 | NumberFormatException |
| toAccount | Enum Fuzzing | enum.txt | 500 | NumberFormatException |
| toAccount | Monetary Fuzzing | monetary.txt | 500 | NumberFormatException |
| toAccount | Invalid Value | Invalid account number | 200 | Destination account is invalid |
| transferAmount | Numeric Fuzzing | numeric-fields-only.txt (Accepted numeric values) | 200 | Transfer success reported |
| transferAmount | Numeric Fuzzing | numeric-fields-only.txt (Negative numeric values) | 200 | Transfer amount is invalid |
| transferAmount | Numeric Fuzzing | numeric-fields-only.txt (Extreme values and malformed numeric inputs) | 500 | NullPointerException |
| transferAmount | String Fuzzing | string.txt | 500 | NumberFormatException |
| transferAmount | Special Character Fuzzing | special-chars.txt | 500 | NumberFormatException |
| transferAmount | Structured Data Fuzzing | structured-data.txt | 500 | NumberFormatException |
| transferAmount | Length Boundary Fuzzing | length-boundary.txt | 500 | NumberFormatException |
| transferAmount | Boolean Fuzzing | boolean.txt | 500 | NumberFormatException |
| transferAmount | Date Fuzzing | date.txt | 500 | NumberFormatException |
| transferAmount | Encoding Fuzzing | Malformed URL encoding (%ZZ, %GG, %2) | 500 | NullPointerException |
| transferAmount | Encoding Fuzzing | Double URL encoding (%2525) | 500 | NumberFormatException |
| transferAmount | Encoding Fuzzing | Valid URL encoding (%30, %31) | 200 | Transfer success reported |
| transferAmount | Enum Fuzzing | enum.txt | 500 | NumberFormatException |
| transferAmount | Monetary Fuzzing | monetary.txt (Accepted monetary values) | 200 | Transfer success reported |
| transferAmount | Monetary Fuzzing | monetary.txt (Zero amounts) | 200 | Transfer success reported |
| transferAmount | Monetary Fuzzing | monetary.txt (Excessive decimal precision) | 200 | Transfer success reported |
| transferAmount | Monetary Fuzzing | monetary.txt (Negative amounts) | 200 | Transfer amount is invalid |
| transferAmount | Monetary Fuzzing | monetary.txt (Extremely large amounts) | 200 | Transfer success reported |
| transferAmount | Monetary Fuzzing | monetary.txt (Scientific notation) | 200 | Transfer success reported |
| transferAmount | Monetary Fuzzing | monetary.txt (Special numeric values) | 200 | To Verify |
| transferAmount | Monetary Fuzzing | monetary.txt (Invalid monetary formats) | 500 | NumberFormatException |
| transferAmount | Invalid Value | Invalid transfer amount | 200 | Transfer amount is invalid |
| transferAmount | Monetary Fuzzing | NaN | 200 | Transfer success reported |
| transferAmount | Monetary Fuzzing | Infinity | 200 | Transaction failed. Please try again later. |
| transferAmount | Monetary Fuzzing | -Infinity | 200 | Transfer amount is invalid |
| transfer | Numeric Fuzzing | numeric-fields-only.txt | 200 | Transfer success reported |
| transfer | String Fuzzing | string.txt | 200 | Transfer success reported |
| transfer | Special Character Fuzzing | special-chars.txt | 200 | Transfer success reported |
| transfer | Structured Data Fuzzing | structured-data.txt | 200 | Transfer success reported |
| transfer | Length Boundary Fuzzing | length-boundary.txt | 200 | Transfer success reported |
| transfer | Boolean Fuzzing | boolean.txt | 200 | Transfer success reported |
| transfer | Date Fuzzing | date.txt | 200 | Transfer success reported |
| transfer | Encoding Fuzzing | encoding.txt | 200 | Transfer success reported |
| transfer | Enum Fuzzing | enum.txt | 200 | Transfer success reported |
| transfer | Monetary Fuzzing | monetary.txt | 200 | Transfer success reported |
| transfer | Invalid Value | Invalid transfer action | 200 | Transfer success reported |


**Observation:**

- The application exhibits inconsistent input validation and error handling between `fromAccount` and `toAccount`.
- Invalid inputs supplied to `fromAccount` are handled through application-level error messages.
- Fuzzing `toAccount` triggers HTTP 500 responses with NumberFormatException.
- Nonexistent account IDs are rejected through application-level error messages.


**Endpoint:** GET /altoromutual/bank/showAccount

| Parameter | Fuzzing Category | Test Input / Wordlist | HTTP Status | Application Behavior |
|---|---|---|---|---|
| listAccounts | Numeric Fuzzing | numeric-fields-only.txt (Parseable integer values) | 500 | NullPointerException |
| listAccounts | Numeric Fuzzing | numeric-fields-only.txt (Invalid numeric formats and out-of-range values) | 500 | NumberFormatException |
| listAccounts | String Fuzzing | string.txt (Numeric strings and certain Unicode inputs, ä¸­æ,123，æ¥æ¬èª，Ã©，ä½ å¥½) | 500 | NullPointerException |
| listAccounts | String Fuzzing | string.txt (Remaining string inputs) | 500 | NumberFormatException |
| listAccounts | Special Character Fuzzing | % | 302 | Redirect |
| listAccounts | Special Character Fuzzing | [, ] | 400 | Bad Request |
| listAccounts | Special Character Fuzzing | #, &, + | 500 | NullPointerException |
| listAccounts | Special Character Fuzzing | special-chars.txt (Remaining payloads) | 500 | NumberFormatException |
| listAccounts | Structured Data Fuzzing | structured-data.txt (Payloads containing square brackets) | 400 | Bad Request |
| listAccounts | Structured Data Fuzzing | structured-data.txt (Remaining payloads) | 500 | NumberFormatException |
| listAccounts | Length Boundary Fuzzing | length-boundary.txt | 500 | NumberFormatException |
| listAccounts | Boolean Fuzzing | boolean.txt (1, 0, -1, 2) | 500 | NullPointerException |
| listAccounts | Boolean Fuzzing | boolean.txt (Remaining payloads) | 500 | NumberFormatException |
| listAccounts | Date Fuzzing | date.txt (20261126, 0, -1, 2147483647, 2147483648) | 500 | NullPointerException |
| listAccounts | Date Fuzzing | date.txt (Remaining payloads) | 500 | NumberFormatException |
| listAccounts | Encoding Fuzzing | encoding.txt (NullPointerException-triggering payloads) | 500 | NullPointerException |
| listAccounts | Encoding Fuzzing | %FF, %FE, %E4%B8%AD, %EF%BB%BF | 500 | IllegalArgumentException |
| listAccounts | Encoding Fuzzing | encoding.txt (Remaining payloads) | 500 | NumberFormatException |
| listAccounts | Enum Fuzzing | enum.txt (Encoded comment text) | 400 | Bad Request |
| listAccounts | Enum Fuzzing | enum.txt (0, 1, -1, 999) | 500 | NullPointerException |
| listAccounts | Enum Fuzzing | enum.txt (Remaining payloads) | 500 | NumberFormatException |
| listAccounts | Monetary Fuzzing | monetary.txt (1, -1, 100) | 500 | NullPointerException |
| listAccounts | Monetary Fuzzing | monetary.txt (Remaining payloads) | 500 | NumberFormatException |
| listAccounts | Invalid Value | Invalid account number | 500 | NullPointerException |

**Conclusion:**

All 10 standard fuzzing categories and business-specific invalid value testing were completed for the `listAccounts` parameter.

The application exhibited inconsistent input validation and error handling, resulting in HTTP redirects, HTTP 400 responses, and HTTP 500 responses with various Java exceptions, including:

- NumberFormatException
- NullPointerException
- IllegalArgumentException

Source code and stack trace analysis confirmed that the account identifier is parsed using Java's Long.parseLong() method.

Invalid numeric formats trigger NumberFormatException, while parseable but nonexistent account identifiers appear to trigger NullPointerException due to missing null checks.

The verbose error responses disclose internal implementation details, source code fragments, stack traces, and server version information.

**Security Finding:**
- Information Disclosure Through Verbose Error Messages (Previously identified; additional evidence collected.)

No additional security vulnerabilities were confirmed during parameter value and type fuzzing.

**Endpoint:** POST /altoromutual/doLogin

| Parameter | Fuzzing Category | Test Input / Wordlist | HTTP Status | Application Behavior |
|---|---|---|---|---|
| uid | Numeric Fuzzing | numeric-fields-only.txt (All payloads) | 302 | Redirect to login.jsp |
| uid | String Fuzzing | string.txt (All payloads) | 302 | Redirect to login.jsp |
| uid | Special Character Fuzzing | special-chars.txt (All payloads) | 302 | Redirect to login.jsp |
| uid | Structured Data Fuzzing | structured-data.txt | 302 | Redirect to login.jsp |
| uid | Length Boundary Fuzzing | length-boundary.txt | 302 | Redirect to login.jsp |
| uid | Boolean Fuzzing | boolean.txt | 302 | Redirect to login.jsp |
| uid | Date Fuzzing | date.txt | 302 | Redirect to login.jsp |
| uid | Encoding Fuzzing | encoding.txt | 302 | Redirect to login.jsp |
| uid | Enum Fuzzing | enum.txt | 302 | Redirect to login.jsp |
| uid | Monetary Fuzzing | monetary.txt | 302 | Redirect to login.jsp |
| uid | Null-like Value Fuzzing | null, undefined, NULL, None | 302 | Redirect to login.jsp |
| uid | Case Variation | JSMITH, Jsmith, jSmith | 302 | Redirect to main.js
| uid | Whitespace Fuzzing | js%20mith, %20, %20%20%20, %09, jsmith%C2%A0 | 302 | Redirect to login.jsp |
| uid | Whitespace Fuzzing | jsmith%20, %20jsmith%20, %20%20jsmith%20%20, %09jsmith, jsmith%09, jsmith%0A, jsmith%0D | 302 | Redirect to main.jsp |
| uid | Invalid Value | Non-existent username | 302 | Redirect to login.jsp |
| passw | Numeric Fuzzing | numeric-fields-only.txt | 302 | Redirect to login.jsp |
| passw | String Fuzzing | string.txt | 302 | Redirect to login.jsp |
| passw | Special Character Fuzzing | special-chars.txt | 302 | Redirect to login.jsp |
| passw | Structured Data Fuzzing | structured-data.txt | 302 | Redirect to login.jsp |
| passw | Length Boundary Fuzzing | length-boundary.txt | 302 | Redirect to login.jsp |
| passw | Boolean Fuzzing | boolean.txt | 302 | Redirect to login.jsp |
| passw | Date Fuzzing | date.txt | 302 | Redirect to login.jsp |
| passw | Encoding Fuzzing | encoding.txt | 302 | Redirect to login.jsp |
| passw | Enum Fuzzing | enum.txt | 302 | Redirect to login.jsp |
| passw | Monetary Fuzzing | monetary.txt | 302 | Redirect to login.jsp |
| passw | Null-like Value Fuzzing | null, undefined, NULL, None | 302 | Redirect to login.jsp |
| passw | Case Variation | DEMO1234, Demo1234 | 302 | Redirect to main.js |
| passw | Whitespace Fuzzing | demo%201234, %20, %20%20%20, %09, demo1234%C2%A0 | 302 | Redirect to login.jsp |
| passw | Whitespace Fuzzing | %20demo1234, demo1234%20, %20demo1234%20, %20%20demo1234%20%20, %09demo1234, demo1234%09, demo1234%0A, demo1234%0D | 302 | Redirect to main.jsp |
| passw | Invalid Value | Incorrect password | 302 | Redirect to login.jsp |
| btnSubmit | Numeric Fuzzing | numeric-fields-only.txt | 302 | Redirect to main.jsp |
| btnSubmit | String Fuzzing | string.txt | 302 | Redirect to main.jsp |
| btnSubmit | Special Character Fuzzing | special-chars.txt | 302 | Redirect to main.jsp |
| btnSubmit | Structured Data Fuzzing | structured-data.txt | 302 | Redirect to main.jsp |
| btnSubmit | Length Boundary Fuzzing | length-boundary.txt | 302 | Redirect to main.jsp |
| btnSubmit | Boolean Fuzzing | boolean.txt | 302 | Redirect to main.jsp |
| btnSubmit | Date Fuzzing | date.txt | 302 | Redirect to main.jsp |
| btnSubmit | Encoding Fuzzing | encoding.txt | 302 | Redirect to main.jsp |
| btnSubmit | Enum Fuzzing | enum.txt | 302 | Redirect to main.jsp |
| btnSubmit | Monetary Fuzzing | monetary.txt | 302 | Redirect to main.jsp |
| btnSubmit | Invalid Value | Unexpected submit button value | 302 | Redirect to main.jsp |

**Observations:**
- Both username and password parameters exhibit consistent leading and trailing whitespace normalization behavior.
- The observed behavior is consistent with Java String.trim().
- Password normalization may affect password integrity and consistency across authentication-related functions.
- Further validation is required to determine security impact.
- No security vulnerability confirmed at this stage.

**Security Assessment:**
- Input normalization behavior identified.
- No security vulnerability confirmed under the tested conditions.


**Endpoint:** POST /altoromutual/sendFeedback

| Parameter | Fuzzing Category | Test Input / Wordlist | HTTP Status | Application Behavior |
|---|---|---|---|---|
| name | Unexpected Value | `12345`, `true`, `null` | 200 | All tested values returned HTTP 200. No security impact identified. |
| name | Special Characters | special-chars.txt | 200 | All tested inputs returned HTTP 200. No security impact demonstrated. |
| name | Encoding & Unicode | encoding.txt, Chinese characters (`啊啊啊`) | 200 | All tested inputs returned HTTP 200. Chinese characters were incorrectly rendered as `å•Šå•Šå•Š`, indicating a character encoding mismatch. No security impact demonstrated. |
| name | Length Boundary | length-boundary.txt and extended-length inputs | 200 / Broken pipe | No field-level length restriction observed within the tested range. Extremely large input resulted in a connection failure. A subsequent normal request returned HTTP 200. No sustained service disruption was observed. |
| email_addr | Invalid Format | `abc`, `test@`, `@example.com` | 200 | 	However, the email you gave is incorrect (abc) and you will not receive a response. |
| email_addr | Unexpected Value | `12345`, `true`, `null` | 200 | However, the email you gave is incorrect (null) and you will not receive a response. |
| email_addr | Special Characters | `%` | 500 | An Error Has Occurred null. Potential improper error handling or URL decoding issue. No security impact demonstrated. |
| email_addr | Special Characters | special-chars.txt (excluding `%`) | 200 | Feedback acknowledgment returned with an invalid email notification. No security impact demonstrated. |
| email_addr | Encoding & Unicode | `%`, `%2`, `%GG`, `%ZZ` | 500 | Malformed percent-encoded inputs triggered "An Error Has Occurred null". Potential URL decoding and error handling weakness. |
| email_addr | Encoding & Unicode | encoding.txt (excluding malformed percent-encoded inputs) | 200 | All remaining tested inputs returned HTTP 200. No security impact demonstrated. |
| email_addr | Length Boundary | length-boundary.txt | 200 | All tested inputs returned HTTP 200 with an invalid email notification. No explicit length restriction was observed within the tested range. No security impact demonstrated. |
| subject | Special Characters | special-chars.txt | 200 | All tested inputs returned HTTP 200 with the standard feedback acknowledgment. No observable response differences or security impact demonstrated. |
| subject | Encoding & Unicode | encoding.txt | 200 | All tested inputs returned HTTP 200 with the standard feedback acknowledgment. No observable response differences or security impact demonstrated. |
| subject | Length Boundary | length-boundary.txt | 200 | All tested inputs returned HTTP 200 with the standard feedback acknowledgment. No observable response differences or security impact demonstrated. |
| comments | Special Characters | `%` | 302 | Redirected to index.jsp. Potential URL decoding or parameter parsing issue. |
| comments | Special Characters | special-chars.txt (excluding `%`) | 200 | All remaining tested inputs returned the standard feedback acknowledgment. No security impact demonstrated. |
| comments | Encoding & Unicode | `%`, `%2`, `%GG`, `%ZZ` | 302 | Malformed percent-encoded inputs triggered a redirect to index.jsp. Potential URL decoding or parameter parsing issue. No security impact demonstrated. |
| comments | Encoding & Unicode | encoding.txt (excluding malformed percent-encoded inputs) | 200 | All remaining tested inputs returned the standard feedback acknowledgment. No security impact demonstrated. |
| comments | Length Boundary | length-boundary.txt | 200 | All tested inputs returned HTTP 200 with the standard feedback acknowledgment. No explicit length restriction was observed within the tested range. No security impact demonstrated. |

**Endpoint:** POST /altoromutual/bank/ccApply

| Parameter | Fuzzing Category | Test Input / Wordlist | HTTP Status | Application Behavior |
|---|---|---|---|---|
| passwd | Length Boundary | length-boundary.txt | 200 | Login Failed: We're sorry, but this username or password was not found in our system. Please try again. |
| passwd | Unexpected Value | `12345`, `true`, `null` | 200 | Login Failed: We're sorry, but this username or password was not found in our system. Please try again. |
| passwd | String Manipulation | Valid password with case variations and leading/trailing whitespace | 200 | Login Failed: We're sorry, but this username or password was not found in our system. Please try again. |
| passwd | Special Characters | special-chars.txt | 200 / 500 | Most special characters resulted in a standard login failure message. Inputs `%` and `'` resulted in HTTP 500 Internal Server Error. Root cause requires further investigation. |
| passwd | Encoding & Unicode | encoding.txt | 200 / 500 | Malformed URL-encoded inputs (`%`, `%2`, `%GG`, `%ZZ`) resulted in HTTP 500 Internal Server Error. All other tested inputs resulted in a standard login failure message. |

**Endpoint:** POST /altoromutual/doSubscribe

| Parameter | Fuzzing Category | Test Input / Wordlist | HTTP Status | Application Behavior |
|---|---|---|---|---|
| txtEmail | Invalid Format | `abc`, `test@`, `@example.com` | 302 | redirect to index.jsp |
| txtEmail | Unexpected Value | `12345`, `true`, `null` | 302 | redirect to index.jsp |
| txtEmail | Special Characters | special-chars.txt | 302 | redirect to index.jsp |
| txtEmail | Encoding & Unicode | encoding.txt, Chinese characters (`啊啊啊`) | 302 | redirect to index.jsp |
| txtEmail | Length Boundary | length-boundary.txt and extended-length inputs | 302 | redirect to index.jsp |
| btnSubmit | Unexpected Value | `12345`, `true`, `null` | 200 | Thank you. Your email gbshanshan@gmail.com has been accepted. |
| btnSubmit | Special Characters | special-chars.txt | 200 | Thank you. Your email gbshanshan@gmail.com has been accepted. |
| btnSubmit | Encoding & Unicode | encoding.txt | 200 | Thank you. Your email gbshanshan@gmail.com has been accepted. |
| btnSubmit | Length Boundary | length-boundary.txt | 200 | Thank you. Your email gbshanshan@gmail.com has been accepted. |


**Endpoint:** POST /altoromutual/admin/addAccount

| Parameter | Fuzzing Category | Test Input / Wordlist | HTTP Status | Application Behavior |
|---|---|---|---|---|
| username | Special Characters | special-chars.txt | 302 | admin.jsp |
| username | Encoding & Unicode | encoding.txt | 302 | admin.jsp |
| username | Length Boundary | length-boundary.txt  | 302 | admin.jsp with application-level error|
| accttypes | Special Characters | special-chars.txt | 302 | admin.jsp |
| accttypes | Encoding & Unicode | encoding.txt | 302 | admin.jsp |
| accttypes | Length Boundary | length-boundary.txt  | 302 | admin.jsp with application-level error |


**Endpoint:** POST /altoromutual/admin/changePassword

| Parameter | Fuzzing Category | Test Input / Wordlist | HTTP Status | Application Behavior |
|---|---|---|---|---|
| username | Special Characters | special-chars.txt |  |  |
| username | Encoding & Unicode | encoding.txt |  |  |
| username | Length Boundary | length-boundary.txt  |  |  |
| accttypes | Special Characters | special-chars.txt |  |  |
| accttypes | Encoding & Unicode | encoding.txt |  |  |
| accttypes | Length Boundary | length-boundary.txt  |  |  |


**Testing Notes:**

- `cfile` and `submit` were excluded from further value fuzzing because they are not directly consumed by FeedbackServlet and no observable response differences were identified during parameter presence fuzzing.
- Representative test inputs were selected based on each parameter's expected format and security sensitivity.
- Injection-specific testing will be performed separately.

<li>Result Verification & Documentation</li>
</ol>


#### <li> HTTP Method Enumeration / Fuzzing </li>

Perform HTTP method enumeration and fuzzing by systematically replacing the original HTTP method with alternative methods, including GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS, TRACE, CONNECT, and unsupported custom methods.

Adjust parameter placement and request format as necessary. Analyze HTTP responses and actual application behavior to identify unexpectedly supported methods, unintended business operations, and potential security issues.

Manually verify anomalous behavior and document the results.

| Endpoints | HTTP Method Enumeration & Fuzzing Results| 
|---|---|
| /altoromutual/bank/doTransfer | GET is supported, Potential vulnerability chaining opportunity: State-changing GET requests may facilitate CSRF attacks against the fund transfer functionality. |
| /altoromutual/bank/doTransfer | The endpoint accepts HEAD requests and returns HTTP 200 without a response body; whether the fund transfer is actually executed remains unverified. |
| /altoromutual/bank/showAccount | The endpoint functionally supports GET requests. POST requests are accepted but return an empty response body. No account retrieval functionality was observed via POST. |

| Endpoint | HTTP Method | HTTP Status | Application Behavior |
|---|---|---|---|
| /altoromutual/bank/doTransfer | POST (Baseline) | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | GET | | Fund transfer functionality supported; state-changing GET requests may facilitate CSRF attacks |
| /altoromutual/bank/doTransfer | PUT | | |
| /altoromutual/bank/doTransfer | PATCH | | |
| /altoromutual/bank/doTransfer | DELETE | | |
| /altoromutual/bank/doTransfer | HEAD | 200 | Empty response body; transfer execution unverified |
| /altoromutual/bank/doTransfer | OPTIONS | | |
| /altoromutual/bank/doTransfer | TRACE | | |
| /altoromutual/bank/doTransfer | CONNECT | | |
| /altoromutual/bank/doTransfer | INVALID | | |

| /altoromutual/bank/showAccount | GET (Baseline) | 200 | Account retrieval functionality supported |
| /altoromutual/bank/showAccount | POST | 200 | Empty response body; no account retrieval functionality observed |
| /altoromutual/bank/showAccount | PUT | | |
| /altoromutual/bank/showAccount | PATCH | | |
| /altoromutual/bank/showAccount | DELETE | | |
| /altoromutual/bank/showAccount | HEAD | | |
| /altoromutual/bank/showAccount | OPTIONS | | |
| /altoromutual/bank/showAccount | TRACE | | |
| /altoromutual/bank/showAccount | CONNECT | | |
| /altoromutual/bank/showAccount | INVALID | | |

| /altoromutual/doLogin | POST (Baseline) | 302 | Redirect to main.js |
| /altoromutual/doLogin | GET | 302 | Redirect to index.jsp; login parameters not confirmed to be processed |
| /altoromutual/doLogin | PUT | 405 | |
| /altoromutual/doLogin | PATCH | 501 | Method [PATCH] is not implemented by this Servlet for this URI |
| /altoromutual/doLogin | DELETE | 405 | |
| /altoromutual/doLogin | HEAD | 302 | Redirect to index.jsp; no response body |
| /altoromutual/doLogin | OPTIONS | 200 | Returns Allow header: GET, HEAD, POST, OPTIONS |
| /altoromutual/doLogin | TRACE | 405 | |
| /altoromutual/doLogin | CONNECT | 501 | HTTP requests using the CONNECT method are not supported |
| /altoromutual/doLogin | INVALID | 501 | Method [INVALID] is not implemented by this Servlet for this URI |


| /altoromutual/bank/sendFeedback | POST (Baseline) | 200 | standard feedback acknowledgment |
| /altoromutual/bank/sendFeedback | GET | 405 |  |
| /altoromutual/bank/sendFeedback | PUT | 405 |  |
| /altoromutual/bank/sendFeedback | PATCH | 501 | Method [PATCH] is not implemented by this Servlet for this URI |
| /altoromutual/bank/sendFeedback | DELETE | 405  |  |
| /altoromutual/bank/sendFeedback | HEAD | 405 |  |
| /altoromutual/bank/sendFeedback | OPTIONS | 200 | Returns Allow header: POST, OPTIONS |
| /altoromutual/bank/sendFeedback | TRACE | 405 |  |
| /altoromutual/bank/sendFeedback | CONNECT | 501 | HTTP requests using the CONNECT method are not supported |
| /altoromutual/bank/sendFeedback | INVALID | 501 | Method [INVALID] is not implemented by this Servlet for this URI |


| /altoromutual/bank/ccApply | POST (Baseline) | 200 | Standard Acknowledgment |
| /altoromutual/bank/ccApply | GET | 405 |  |
| /altoromutual/bank/ccApply | PUT | 405 |  |
| /altoromutual/bank/ccApply | PATCH | 501 | Method [PATCH] is not implemented by this Servlet for this URI |
| /altoromutual/bank/ccApply | DELETE | 405 |  |
| /altoromutual/bank/ccApply | HEAD | 405 |  |
| /altoromutual/bank/ccApply | OPTIONS | 200 | Returns Allow header: POST, OPTIONS |
| /altoromutual/bank/ccApply | TRACE | 405 |  |
| /altoromutual/bank/ccApply | CONNECT | 501 | HTTP requests using the CONNECT method are not supported |
| /altoromutual/bank/ccApply | INVALID | 501 | Method [INVALID] is not implemented by this Servlet for this URI |


| /altoromutual/doSubscribe | POST (Baseline) | 200 | Thank you Acknowledgement |
| /altoromutual/doSubscribe | GET | 405 | |
| /altoromutual/doSubscribe | PUT | 405 | |
| /altoromutual/doSubscribe | PATCH | 501 |Method [PATCH] is not implemented by this Servlet for this URI |
| /altoromutual/doSubscribe | DELETE | 405 | |
| /altoromutual/doSubscribe | HEAD | 405 | |
| /altoromutual/doSubscribe | OPTIONS | 200 | Returns Allow header: POST, OPTIONS |
| /altoromutual/doSubscribe | TRACE | 405 | |
| /altoromutual/doSubscribe | CONNECT |501 | HTTP requests using the CONNECT method are not supported |
| /altoromutual/doSubscribe | INVALID | 501 | Method [INVALID] is not implemented by this Servlet for this URI |

| Endpoint | HTTP Method | Status Code | Observation |
|---|---|---|---|
| /altoromutual/admin/addAccount | POST (Baseline) | 302 | admin.jsp |
| /altoromutual/admin/addAccount | GET | 405 | |
| /altoromutual/admin/addAccount | PUT | 405 | |
| /altoromutual/admin/addAccount | PATCH | 501 | Method [PATCH] is not implemented by this Servlet for this URI |
| /altoromutual/admin/addAccount | DELETE |405 | |
| /altoromutual/admin/addAccount | HEAD | | 405 |
| /altoromutual/admin/addAccount | OPTIONS | 200 | Returns Allow header: POST, OPTIONS |
| /altoromutual/admin/addAccount | TRACE |405 | |
| /altoromutual/admin/addAccount | CONNECT | 501 | HTTP requests using the CONNECT method are not supported |
| /altoromutual/admin/addAccount | INVALID | 501 | Method [INVALID] is not implemented by this Servlet for this URI |

| Endpoint | HTTP Method | Status Code | Observation |
|---|---|---|---|
| /altoromutual/admin/changePassword | POST (Baseline) | 302 | admin.jsp |
| /altoromutual/admin/changePassword | GET | 405 | |
| /altoromutual/admin/changePassword | PUT | 405 | |
| /altoromutual/admin/changePassword | PATCH | 501 | Method [PATCH] is not implemented by this Servlet for this URI |
| /altoromutual/admin/changePassword | DELETE | 405 | |
| /altoromutual/admin/changePassword | HEAD | 405 | |
| /altoromutual/admin/changePassword | OPTIONS | 200 | Returns Allow header: POST, OPTIONS |
| /altoromutual/admin/changePassword | TRACE | 405 | |
| /altoromutual/admin/changePassword | CONNECT | 501 | HTTP Status 501 – Not Implemented |
| /altoromutual/admin/changePassword | INVALID | 501 | Method [INVALID] is not implemented by this Servlet for this URI |


| Endpoint | HTTP Method | Status Code | Observation |
|---|---|---|---|
| /altoromutual/admin/addUser | POST (Baseline) | 302 | admin.jsp |
| /altoromutual/admin/addUser | GET | 405 | |
| /altoromutual/admin/addUser | PUT | 405 | |
| /altoromutual/admin/addUser | PATCH | 501 | Method [PATCH] is not implemented by this Servlet for this URI |
| /altoromutual/admin/addUser | DELETE | 405 | |
| /altoromutual/admin/addUser | HEAD | 405 | |
| /altoromutual/admin/addUser | OPTIONS | 200 | Returns Allow header: POST, OPTIONS |
| /altoromutual/admin/addUser | TRACE | 405 | |
| /altoromutual/admin/addUser | CONNECT | 501 | HTTP Status 501 – Not Implemented |
| /altoromutual/admin/addUser | INVALID | 501 | Method [INVALID] is not implemented by this Servlet for this URI |


#### <li> Data Format Enumeration / Fuzzing</li>

Perform data format enumeration and fuzzing by systematically testing alternative request body formats, Content-Type header variations, and character encodings.

Analyze HTTP responses and actual application behavior to identify unexpectedly supported data formats, inconsistent
request parsing, improper input validation, and potential security issues.

Manually verify anomalous behavior and document the results.

**Endpoint:** POST /altoromutual/bank/doTransfer

| Endpoint | Testing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| /altoromutual/bank/doTransfer | Data Format Fuzzing | URL-Encoded Form (Baseline) | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Data Format Fuzzing | JSON | 500 | NumberFormatException |
| /altoromutual/bank/doTransfer | Data Format Fuzzing | Multipart Form | 500 | NumberFormatException |
| /altoromutual/bank/doTransfer | Data Format Fuzzing | XML (application/xml) | | |
| /altoromutual/bank/doTransfer | Data Format Fuzzing | XML (text/xml) | | |
| /altoromutual/bank/doTransfer | Data Format Fuzzing | Plain Text | | |
| /altoromutual/bank/doTransfer | Data Format Fuzzing | Binary Data | | |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Missing Content-Type | 500 | NumberFormatException |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Empty Content-Type | 500 | NumberFormatException |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Invalid Content-Type | 500 | NumberFormatException |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Mismatched Content-Type (text/plain with URL-encoded body) | 500 | NumberFormatException |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Uppercase Content-Type | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Mixed-Case Content-Type | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Duplicate Content-Type (Form, Form) | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Duplicate Content-Type (Form, JSON) | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Content-Type Header Fuzzing | Duplicate Content-Type (JSON, Form) | 500 | NumberFormatException |
| /altoromutual/bank/doTransfer | Charset Fuzzing | UTF-8 | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Charset Fuzzing | ISO-8859-1 | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Charset Fuzzing | US-ASCII | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Charset Fuzzing | UTF-16 | 500 | NumberFormatException |
| /altoromutual/bank/doTransfer | Charset Fuzzing | Unknown Charset (charset=invalid) | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Charset Fuzzing | Empty Charset (charset=) | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Charset Fuzzing | Numeric Charset (charset=123) | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Charset Fuzzing | Missing Charset Value (charset) | 200 | Transfer success reported |
| /altoromutual/bank/doTransfer | Charset Fuzzing | Missing Charset Parameter | | |

<b>Notes</b>
The endpoint appears to support only application/x-www-form-urlencoded for POST body parameter parsing. All tested alternative content types (application/json, multipart/form-data, text/plain, and application/xml) trigger HTTP 500 errors with a NumberFormatException, exposing detailed Java stack traces.

**Endpoint:** POST /altoromutual/doLogin

| Endpoint | Testing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| /altoromutual/doLogin | Data Format Fuzzing | URL-Encoded Form (Baseline) | | |
| /altoromutual/doLogin | Data Format Fuzzing | JSON | 302 | Redirect to login.js |
| /altoromutual/doLogin | Data Format Fuzzing | Multipart Form | 302 | Redirect to login.js |
| /altoromutual/doLogin | Data Format Fuzzing | XML (application/xml) | | |
| /altoromutual/doLogin | Data Format Fuzzing | XML (text/xml) | | |
| /altoromutual/doLogin | Data Format Fuzzing | Plain Text | 302 | Redirect to login.js |
| /altoromutual/doLogin | Data Format Fuzzing | Binary Data | | |


**Endpoint:** POST /altoromutual/sendFeedback

| Endpoint | Testing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| /altoromutual/sendFeedback | Data Format Fuzzing | URL-Encoded Form (Baseline) | | |
| /altoromutual/sendFeedback | Data Format Fuzzing | JSON | 302 | Redirect to index.js |
| /altoromutual/sendFeedback | Data Format Fuzzing | Multipart Form | 302 | Redirect to index.js |
| /altoromutual/sendFeedback | Data Format Fuzzing | XML (application/xml) | | |
| /altoromutual/sendFeedback | Data Format Fuzzing | XML (text/xml) | | |
| /altoromutual/sendFeedback | Data Format Fuzzing | Plain Text | 302 | Redirect to index.js |
| /altoromutual/sendFeedback | Data Format Fuzzing | Binary Data | | |

**Endpoint:** POST /altoromutual/bank/ccApply

| Endpoint | Testing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| /altoromutual/bank/ccApply | Data Format Fuzzing | URL-Encoded Form (Baseline) | | |
| /altoromutual/bank/ccApply | Data Format Fuzzing | JSON | 500 | HTTP Status 500 – Internal Server Error |
| /altoromutual/bank/ccApply | Data Format Fuzzing | Multipart Form | 500 | HTTP Status 500 – Internal Server Error |
| /altoromutual/bank/ccApply | Data Format Fuzzing | XML (application/xml) | 500 | HTTP Status 500 – Internal Server Error |
| /altoromutual/bank/ccApply | Data Format Fuzzing | XML (text/xml) | 500 | HTTP Status 500 – Internal Server Error |
| /altoromutual/bank/ccApply | Data Format Fuzzing | Plain Text | 500 | HTTP Status 500 – Internal Server Error |
| /altoromutual/bank/ccApply | Data Format Fuzzing | Binary Data | | |

**Endpoint:** POST /altoromutual/doSubscribe

| Endpoint | Testing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| /altoromutual/doSubscribe | Data Format Fuzzing | URL-Encoded Form (Baseline) | | |
| /altoromutual/doSubscribe | Data Format Fuzzing | JSON | 302 | redirect to index.jsp |
| /altoromutual/doSubscribe | Data Format Fuzzing | Multipart Form | 302 | redirect to index.jsp |
| /altoromutual/doSubscribe | Data Format Fuzzing | XML (application/xml) | 302 | redirect to index.jsp |
| /altoromutual/doSubscribe | Data Format Fuzzing | XML (text/xml) | 302 | redirect to index.jsp |
| /altoromutual/doSubscribe | Data Format Fuzzing | Plain Text | 302 | redirect to index.jsp |
| /altoromutual/doSubscribe | Data Format Fuzzing | Binary Data | 302 | redirect to index.jsp |

**Endpoint:** POST /altoromutual/admin/addAccount

| Endpoint | Testing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| /altoromutual/admin/addAccount | Data Format Fuzzing | URL-Encoded Form (Baseline) | 302 | admin.jsp |
| /altoromutual/admin/addAccount | Data Format Fuzzing | JSON | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addAccount | Data Format Fuzzing | Multipart Form | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addAccount | Data Format Fuzzing | XML (application/xml) | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addAccount | Data Format Fuzzing | XML (application/xml) | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addAccount | Data Format Fuzzing | Plain Text | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addAccount | Data Format Fuzzing | Binary Data | 302 | admin.jsp with application-level error |


**Endpoint:** POST /altoromutual/admin/changePassword

| Endpoint | Testing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| /altoromutual/admin/changePassword | Data Format Fuzzing | URL-Encoded Form (Baseline) | 302 | admin.jsp |
| /altoromutual/admin/changePassword | Data Format Fuzzing | JSON | 302 | admin.jsp with application-level error |
| /altoromutual/admin/changePassword | Data Format Fuzzing | Multipart Form | 302 | admin.jsp with application-level error |
| /altoromutual/admin/changePassword | Data Format Fuzzing | XML (application/xml) | 302 | admin.jsp with application-level error |
| /altoromutual/admin/changePassword | Data Format Fuzzing | XML (text/xml) | 302 | admin.jsp with application-level error |
| /altoromutual/admin/changePassword | Data Format Fuzzing | Plain Text | 302 | admin.jsp with application-level error |
| /altoromutual/admin/changePassword | Data Format Fuzzing | Binary Data | 302 | admin.jsp with application-level error |


**Endpoint:** POST /altoromutual/admin/addUser

| Endpoint | Testing Category | Test Input | HTTP Status | Application Behavior |
|---|---|---|---|---|
| /altoromutual/admin/addUser | Data Format Fuzzing | URL-Encoded Form (Baseline) | 302 | admin.jsp |
| /altoromutual/admin/addUser | Data Format Fuzzing | JSON | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addUser | Data Format Fuzzing | Multipart Form | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addUser | Data Format Fuzzing | XML (application/xml) | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addUser | Data Format Fuzzing | XML (text/xml) | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addUser | Data Format Fuzzing | Plain Text | 302 | admin.jsp with application-level error |
| /altoromutual/admin/addUser | Data Format Fuzzing | Binary Data | 302 | admin.jsp with application-level error |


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
| Session Invalidation after Password Change | Black-box| | 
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


**Endpoint:** POST /altoromutual/bank/doTransfer

| Endpoint | Test Case | Application Behavior |
|---|---|---|
| /altoromutual/bank/doTransfer | Remove AltoroAccounts Cookie | Transfer success reported |
| /altoromutual/bank/doTransfer | Remove JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/doTransfer | Empty AltoroAccounts Cookie | Transfer success reported |
| /altoromutual/bank/doTransfer | Empty JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/doTransfer | Invalid AltoroAccounts Cookie | Transfer success reported |
| /altoromutual/bank/doTransfer | Invalid JSESSIONID Cookie | 302 redirect to login.jsp |


**Endpoint:** GET /altoromutual/bank/showAccount

| /altoromutual/bank/showAccount | Remove AltoroAccounts Cookie | Successfully show account |
| /altoromutual/bank/showAccount | Remove JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/showAccount | Empty AltoroAccounts Cookie | Successfully show account |
| /altoromutual/bank/showAccount | Empty JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/showAccount | Invalid AltoroAccounts Cookie | Successfully show account |
| /altoromutual/bank/showAccount | Invalid JSESSIONID Cookie | 302 redirect to login.jsp |


**Endpoint:** POST /altoromutual/sendFeedback

| Test Case | HTTP Status | Application Behavior |
|---|---|---|
| With JSESSIONID | 200 | Standard feedback acknowledgment. |
| Without JSESSIONID | 200 | Standard feedback acknowledgment. |


**Endpoint:** POST /altoromutual/bank/ccApply

| Endpoint | Test Case | Application Behavior |
|---|---|---|
| /altoromutual/bank/ccApply | Remove AltoroAccounts Cookie | 200 Standard acknowledgment Message |
| /altoromutual/bank/ccApply | Remove JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/ccApply | Empty AltoroAccounts Cookie | 200 Standard acknowledgment Message |
| /altoromutual/bank/ccApply | Empty JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/bank/ccApply | Invalid AltoroAccounts Cookie | 200 Standard acknowledgment Message |
| /altoromutual/bank/ccApply | Invalid JSESSIONID Cookie | 302 redirect to login.jsp |


**Endpoint:** POST /altoromutual/doSubscribe

| Endpoint | Test Case | Application Behavior |
|---|---|---|
| /altoromutual/doSubscribe | Remove AltoroAccounts Cookie | 200 Thank you |
| /altoromutual/doSubscribe | Remove JSESSIONID Cookie | 200 Thank you |
| /altoromutual/doSubscribe | Empty AltoroAccounts Cookie | 200 Thank you |
| /altoromutual/doSubscribe | Empty JSESSIONID Cookie | 200 Thank you |
| /altoromutual/doSubscribe | Invalid AltoroAccounts Cookie | 200 Thank you |
| /altoromutual/doSubscribe | Invalid JSESSIONID Cookie | 200 Thank you |


**Endpoint:** POST /altoromutual/admin/addAccount

| Endpoint | Test Case | Application Behavior |
|---|---|---|
| /altoromutual/admin/addAccount | Remove AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/addAccount | Remove JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/admin/addAccount | Empty AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/addAccount | Empty JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/admin/addAccount | Invalid AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/addAccount | Invalid JSESSIONID Cookie | 302 redirect to login.jsp |


**Endpoint:** POST /altoromutual/admin/changePassword

| Endpoint | Test Case | Application Behavior |
|---|---|---|
| /altoromutual/admin/changePassword | Remove AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/changePassword | Remove JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/admin/changePassword | Empty AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/changePassword | Empty JSESSIONID Cookie| 302 redirect to login.jsp |
| /altoromutual/admin/changePassword | Invalid AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/changePassword | Invalid JSESSIONID Cookie | 302 redirect to login.jsp |


**Endpoint:** POST /altoromutual/admin/addUser

| Endpoint | Test Case | Application Behavior |
|---|---|---|
| /altoromutual/admin/addUser | Remove AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/addUser | Remove JSESSIONID Cookie | 302 redirect to login.jsp |
| /altoromutual/admin/addUser | Empty AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/addUser | Empty JSESSIONID Cookie| 302 redirect to login.jsp |
| /altoromutual/admin/addUser | Invalid AltoroAccounts Cookie | 302 admin.jsp |
| /altoromutual/admin/addUser | Invalid JSESSIONID Cookie | 302 redirect to login.jsp |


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



<li>/altoromutual/sendFeedback</li>

**Status:** Not Applicable (N/A)

Feedback submission is a public function that does not require any specific user role or privilege.

No authorization enforcement testing was performed because no protected resources or restricted operations were identified within this endpoint.


<li>/altoromutual/bank/ccApply</li>

| Test Case | Testing Action | Expected Result | Actual Result |
|---|---|---|---|
| Unauthenticated Access | Unauthenticated User | 302 Redirect to login.jsp | Pass |
| Authorized Access | User jsmith with valid own password | Granted | Pass |
| Authorized Access | User sspeed with valid own password | Granted | Pass |
| Admin Access | Admin with valid own password | Granted | Pass |
| Horizontal Privilege Escalation | Cross-user resource access | Not Applicable | N/A |
| Vertical Privilege Escalation | Access to privileged functionality | Not Applicable | N/A |


<li>POST /altoromutual/doSubscribe</li>

Not Applicable - This endpoint provides public functionality
and does not involve user-specific resources or role-based
access restrictions.

<li>POST /altoromutual/admin/addAccount</li>
<b>Privilege Escalation Testing</b>

| Test Case | Testing Action | Expected Result | Actual Result |
|---|---|---|---|
| Authorized Access | User Admin → Account admin | Granted | Pass |
| Vertical Privilege Escalation | User sspeed → Account sspeed | Denied | Fail |
| Vertical + Horizontal Privilege Escalation | User sspeed → Account jsmith | Denied | Fail |
| Vertical + Horizontal Privilege Escalation | User jsmith → Account sspeed | Denied | Fail |
| Vertical Privilege Escalation (targeting admin) | User sspeed → Account admin | Denied | Fail |
| Unauthenticated Access | No session → Account admin | Denied | Pass |


<li>POST /altoromutual/admin/changePassword</li>
<b>Privilege Escalation Testing</b>

| Test Case | Testing Action | Expected Result | Actual Result |
|---|---|---|---|
| Authorized Access | User Admin → Account admin | Granted | Pass |
| Vertical Privilege Escalation | User sspeed → Account sspeed | Denied | Failed |
| Vertical + Horizontal Privilege Escalation | User sspeed → Account jsmith | Denied | Failed |
| Vertical + Horizontal Privilege Escalation | User jsmith → Account sspeed | Denied | Failed |
| Vertical Privilege Escalation (targeting admin) | User sspeed → Account admin | Denied |  Failed |
| Unauthenticated Access | No session → Account admin | Denied | Pass |

<li>POST /altoromutual/admin/addUser</li>
<b>Privilege Escalation Testing</b>

| Test Case | Testing Action | Expected Result | Actual Result |
|---|---|---|---|
| Authorized Access | User Admin -> User tom Granted | Pass |
| Vertical Privilege Escalation | User sspeed → Account sspeed | Denied | Fail |
| Unauthenticated Access | No session → Account admin | Denied | Pass |


<b>Client-Side Authorization Tampering</b>

Unauthorized account access is already possible without modifying the `AltoroAccounts` cookie due to the confirmed
BOLA/IDOR vulnerability.

Therefore, the independent security impact of tampering with the `AltoroAccounts` cookie cannot be determined
through the current black-box authorization tests.

**Status:** Inconclusive

**Follow-up:**
- Review server-side usage of the `AltoroAccounts` cookie.
- Retest after remediation of the BOLA/IDOR vulnerability.

</ol> 

</ol>


### Phase 5: Input Validation & Injection

**Endpoint:** POST /altoromutual/bank/doTransfer

| Test Case | Application Behavior |
|---|---|
| CSRF | Confirmed |
| IDOR | Confirmed |
| SQLI | Not Detected  |

**Endpoint:** GET /altoromutual/bank/showAccount

| Test Case | Application Behavior |
|---|---|
| IDOR | Confirmed |
| SQLI | Not Detected  |
| XSS | Not Detected  |
| CORS | No Access-Control-Allow-Origin or Access-Control-Allow-Credentials headers were returned when requests were submitted with untrusted origins. No CORS misconfiguration was identified under the tested conditions. |
| HTTP Parameter Pollution (HPP) | Not Detected |
| Host Header Injection | Modifying the Host header did not affect the response, suggesting that the endpoint's business logic may not depend on the Host header. No Host Header Injection vulnerability was detected in this test. |

**Tool:** sqlmap

```
sqlmap -r showAccount.txt -p listAccounts  --level=1  --risk=1  --batch
sqlmap -r showAccount.txt -p listAccounts  --level=5  --risk=1  --batch  --flush-session
sqlmap -r showAccount.txt -p listAccounts,AltoroAccounts  --level=2  --risk=1   --batch
sqlmap -r showAccount.txt -p AltoroAccounts  --base64=AltoroAccounts  --level=2  --risk=1 --batch
```

| Injection Point | Location | Result 
|---|---|---|
| listAccounts | Query Parameter | Not Detected |
| AltoroAccounts | Cookie | Not Detected |
| AltoroAccounts (Base64-aware) | Cookie | Not Detected |

**Endpoint:** POST /altoromutual/doLogin

| Test Case | Application Behavior |
|---|---|
| SQLI | Confirmed  |
| XSS | Not Detected |
| Username Enumeration | Not Detected |
| Authentication Bypass | Confirmed |
| Rate Limiting Missing | Confirmed |
| Account Lockout Missing | Confirmed |

```
sqlmap -r doLogin.txt -p uid,passw --level=1 --risk=1 --batch
```

**Endpoint:** POST /altoromutual/sendFeedback

| Test Case | Testing Result | Notes / Evidence |
|---|---|---|
| Reflected XSS | Confirmed | See detailed vulnerability findings. |
| Stored XSS | Confirmed | See detailed vulnerability findings. |
| SQL Injection | Confirmed | See detailed vulnerability findings. |
| HTTP Parameter Pollution | Not Detected | Covered by duplicate parameter testing during Phase 3 (Parameter Presence Fuzzing). No security impact was demonstrated. |
| Command Injection | Not Applicable | No reachable OS command execution sinks were identified within the reviewed feedback submission and retrieval workflow. |
| Path Traversal | Not Applicable | No user-controlled file paths or reachable file access sinks were identified within the reviewed workflow. |
| SSTI | Not Applicable | No user-controlled template construction or server-side template expression evaluation was identified within the reviewed workflow. |
| XXE | Not Applicable | No XML parsing functionality or user-controlled XML processing was identified within the reviewed workflow. |

**Endpoint:** POST /altoromutual/bank/ccApply

| Test Case | Application Behavior | Notes / Evidence |
|---|---|---|
| Reflected XSS | Not Detected | The `passwd` parameter is not reflected in the HTTP response. Both success and failure responses display static application content. |
| Stored XSS | Not Applicable | No password persistence or storage functionality was identified in the reviewed workflow. |
| SQLI | Confirmed | See detailed vulnerability findings. |


**Endpoint:** POST /altoromutual/doSubscribe

| Test Case | Testing Result | Notes / Evidence |
|---|---|---|
| SQL Injection | Not Detected | Automated testing using sqlmap identified no injectable parameters. Source code review confirmed that no database operations or SQL execution sinks exist within the reviewed Servlet. |
| Reflected XSS | Not Detected | All tested XSS payloads were rejected by server-side email format validation, resulting in HTTP 302 redirects to index.jsp. No JavaScript execution was observed. |

**Endpoint:** POST /altoromutual/admin/addAccount

| Test Case | Testing Result | Notes / Evidence |
|---|---|---|
| SQL Injection | Confirmed | See detailed vulnerability findings. |
| CSRF | Confirmed | See detailed vulnerability findings. |
| XXE | Not Applicable | No XML parsing involved; request body is x-www-form-urlencoded. |
| Broken Access Control / Privilege Escalation | Confirmed | See detailed vulnerability findings. |
| SSTI | Not Applicable | No template engine processes user input. |
| HTTP Parameter Pollution (HPP) | Not Detected | Duplicate `accttypes` parameters in a single request caused the server to silently use only the first occurrence (see earlier debugging where this caused an unintended empty-value submission). |
| NoSQL Injection | Not Applicable | The assessed backend uses a relational database. |
| Stored XSS | Confirmed | See detailed vulnerability findings. |
| Command Injection | Not Applicable | No evidence of OS command execution (`Runtime.exec`, `ProcessBuilder`) in the reviewed code path. |
| LDAP Injection | Not Applicable | No LDAP backend involved in this functionality. |
| XPath Injection | Not Applicable | No XML/XPath processing involved. |
| Mass Assignment | Not Applicable | Only two well-defined parameters accepted; no object-binding framework in use. |
| Open Redirect | Not Applicable | No redirect/URL parameter present in this endpoint. |

**Endpoint:** POST /altoromutual/admin/changePassword

| Test Case | Testing Result | Notes / Evidence |
|---|---|---|
| SQL Injection | Confirmed | See detailed vulnerability findings. |
| CSRF | Confirmed | See detailed vulnerability findings. |


**Endpoint:** POST /altoromutual/admin/addUser

| Test Case | Testing Result | Notes / Evidence |
|---|---|---|
| SQL Injection | Confirmed | See detailed vulnerability findings. |
| Stored XSS | Confirmed | See detailed vulnerability findings. |
| CSRF | Confirmed | See detailed vulnerability findings. |

**Conclusion:**

No SQL injection vulnerabilities were detected through automated testing of the identified injection points.



### Phase 6: Business Logic & Workflow

#### 6.1 Endpoint-Level Business Logic Testing


**Endpoint:** GET /altoromutual/bank/doTransfer

| Test Case | Application Behavior |
|---|---|
| Race Condition | Confirmed |
| Workflow Bypass | N/A - No mandatory multi-step workflow or intermediate business state identified. |

**Endpoint:** GET /altoromutual/bank/showAccount

Not Applicable


**Endpoint:** POST /altoromutual/doLogin

Not Applicable - No additional endpoint-specific business logic or multi-step workflow was identified. Authentication-related business rules are covered under Authentication Testing.


**Endpoint:** POST /altoromutual/sendFeedback

Not Applicable

**Endpoint:** POST /altoromutual/bank/ccApply

| Test Case | Application Behavior |
|---|---|
| Password Revalidation | Confirmed - Boolean-Based SQL Injection allows bypassing password verification with an invalid password. |
| Workflow Bypass | Confirmed - Direct access to applysuccess.jsp bypasses the required password revalidation workflow. |
| Password Case Sensitivity | Observed in Source Code - Password is converted to lowercase before verification. Security impact not independently validated. |
| Repeated Submission | No additional impact identified. Repeated requests consistently returned the same success response. No persistent application state or duplicate business operation was observed. |
| Transaction Integrity | N/A - No actual credit card application creation or persistent transaction operation is implemented in the reviewed Servlet. |

**Endpoint:** POST /altoromutual/doSubscribe

Not Applicable

**Endpoint:** POST /altoromutual/admin/addAccount

| Test Case | Application Behavior |
|---|---|
| Business Logic — Function Usage Limits (Duplicate Accounts / Rate Limiting) | Not Tested 
|

#### 6.2 Cross-Endpoint Business Logic & Workflow Testing


### Phase 7: Validation & Reporting



