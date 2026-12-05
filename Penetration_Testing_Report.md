# Web Application Penetration Testing Report

## Altoro Mutual

**Classification:** [ Public Portfolio]  
**Prepared by:** [Shan Shan]  
**Assessment Period:** [10/30/2026 – 11/24/2026]  
**Report Date:** [11/24/2026]  
**Version:** 0.1  
**Status:** Draft – Assessment in Progress

---

## Document Control

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | | | Initial draft |

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Assessment Objectives](#2-assessment-objectives)
3. [Scope and Limitations](#3-scope-and-limitations)
4. [Application Overview](#4-application-overview)
5. [Testing Methodology](#5-testing-methodology)
6. [Risk Rating Methodology](#6-risk-rating-methodology)
7. [Summary of Findings](#7-summary-of-findings)
8. [Detailed Vulnerability Findings](#8-detailed-vulnerability-findings)
9. [Remediation Roadmap](#9-remediation-roadmap)
10. [Conclusion](#10-conclusion)
11. [Appendices](#11-appendices)

---

## 1. Executive Summary

This penetration test assessed the AltoroJ web application across a local
lab deployment and a remote demo deployment. The assessment examined
whether security weaknesses could expose customer information, allow
unauthorized use of banking functions, or compromise the integrity of
account and transaction data.

<!-- After testing, summarize the most significant confirmed findings,
identify the affected environments, and state the top remediation priority. -->

### 1.1 Assessment Overview

[Summarize the purpose, scope, and nature of the assessment. Identify the application as a deliberately vulnerable training application and describe the authorized lab context.]

### 1.2 Overall Security Posture

[Summarize the overall security posture based on confirmed findings and tested scope.]

### 1.3 Key Risks

- [Key risk 1]
- [Key risk 2]
- [Key risk 3]

### 1.4 Key Recommendations

- [Recommendation 1]
- [Recommendation 2]
- [Recommendation 3]

## 2. Assessment Objectives

- Identify security weaknesses in the web application and its APIs.
- Evaluate authentication, session management, and authorization controls.
- Assess input validation and business logic security.
- Validate exploitability and potential business impact in the authorized environment.
- Provide actionable remediation recommendations.

## 3. Scope and Limitations

### 3.1 In-Scope Assets

| Asset ID | Application / URL | Environment | Authorized Testing Scope |
|---|---|---|---|
| A-01 | [Local lab URL] | Local lab | [Permitted activities] |

<!-- Add public demo assets only if the applicable authorization permits the activities. Keep public demo evidence separate from local lab evidence. -->

### 3.2 Out-of-Scope Assets and Activities

- [Excluded hosts, services, and activities]

### 3.3 Assessment Approach

| Attribute | Details |
|---|---|
| Assessment Type | [Black-box / Gray-box / White-box] |
| Testing Period | |
| Authorization / Rules of Engagement | |
| Application Version / Commit | |
| Test Data | [Synthetic / lab data] |

### 3.4 Limitations

- [Untested functionality, unavailable accounts, environment differences, time constraints]

## 4. Application Overview

### 4.1 Application Description

[Describe the application and its business functions.]

### 4.2 Technology Stack

| Component | Technology | Evidence / Confidence |
|---|---|---|
| Frontend | | |
| Backend | | |
| Application Server | | |
| Database | | |
| Authentication | | |

### 4.3 Application Architecture and Modules

[Describe the architecture and major application modules.]

<!-- ![Application Mapping](./images/Altoro_Mutual_Application_Mapping.drawio.png) -->

### 4.4 User Roles

| Role | Description | Access Level |
|---|---|---|
| Unauthenticated User | | |
| Authenticated User | | |
| Administrator | | |

## 5. Testing Methodology

### 5.1 Methodology and References

[Describe the assessment approach and applicable references, such as OWASP WSTG, only where actually used.]

| Phase | Testing Activities | Status |
|---|---|---|
| 1. Reconnaissance | Technology and service identification | [Status] |
| 2. Application Mapping | Application modules, roles, and attack surface | [Status] |
| 3. Enumeration & Fuzzing | Endpoint, parameter, HTTP method, and data format discovery | [Status] |
| 4. Authentication & Authorization | Identity, session, and access control testing | [Status] |
| 5. Input Validation & Injection | Applicable input handling and injection tests | [Status] |
| 6. Business Logic & Workflow | Business rules, state transitions, and workflow security | [Status] |
| 7. Validation & Reporting | Reproduction, impact validation, risk rating, and reporting | [Status] |

### 5.2 Tools Used

| Tool | Version | Purpose |
|---|---|---|
| [Tool] | | |

### 5.3 Testing Coverage

| Module / Endpoint | Test Category | Environment | Result | Evidence / Finding ID |
|---|---|---|---|---|
| | | | | |

<!-- Suggested results: Tested – No Finding Observed, Finding Confirmed, Inconclusive, Not Tested, Not Applicable. -->

## 6. Risk Rating Methodology

[Use CVSS v4.0 or another explicitly selected methodology consistently. Document any business-context adjustments separately.]

| Severity | CVSS v4.0 Base Score |
|---|---|
| Critical | 9.0–10.0 |
| High | 7.0–8.9 |
| Medium | 4.0–6.9 |
| Low | 0.1–3.9 |
| None | 0.0 |
| Informational | Not scored |

[Explain how exploitability, prerequisites, technical impact, and business context are evaluated.]

## 7. Summary of Findings

### 7.1 Findings by Severity

<!-- Count confirmed findings only. Leave blank until calculated. -->

| Critical | High | Medium | Low | Informational | Total |
|---|---|---|---|---|---|
| | | | | | |

### 7.2 Confirmed Findings

| Finding ID | Vulnerability | Affected Asset | Severity | CVSS | Status |
|---|---|---|---|---|---|
| | | | | | |

## 8. Detailed Vulnerability Findings

<!-- Duplicate the following section for each confirmed vulnerability. Keep unconfirmed candidates in the draft tracker in Appendix A. -->

### Finding: Sensitive State-Changing Operation Accessible via GET Method

**Severity:** Medium (Provisional)

**Affected Endpoint:** `GET /altoromutual/bank/doTransfer`

**CWE:** CWE-352 (Related)

**OWASP WSTG:** WSTG-CONF-06, WSTG-SESS-05

#### Description

The `doTransfer` endpoint accepts both GET and POST requests
for fund transfer operations. This violates RFC 9110 §9.2.1,
which defines GET as a safe HTTP method that should not be
used to request state changes.

#### Evidence

The original POST request was converted into a GET request
with parameters moved to the query string.

```http
GET /altoromutual/bank/doTransfer?fromAccount=800003&toAccount=800002&transferAmount=200&transfer=Transfer+Money HTTP/1.1
Host: 127.0.0.1:8082
Cookie: JSESSIONID=...
```

The application returned the same transfer success message
as the POST request.

Actual account balance changes are pending verification.

#### Impact

Allowing fund transfers via GET increases the potential
attack surface for CSRF and unintended transactions.

Transaction parameters may also be exposed through browser
history, server logs, and intermediary systems.

#### Remediation

- Restrict the endpoint to POST requests only.
- Reject GET requests with `405 Method Not Allowed`.
- Implement server-side CSRF token validation.
- Configure appropriate SameSite session cookie attributes.

---

### Finding: Cross-Site Request Forgery (CSRF) in Fund Transfer Function

**Severity:** High

**Affected Endpoint:** `POST /altoromutual/bank/doTransfer`

**CWE:** CWE-352 (Cross-Site Request Forgery)

**OWASP WSTG Reference:** WSTG-SESS-05

#### Description

The `doTransfer` endpoint, which performs sensitive fund transfer operations, does not implement any CSRF protection mechanisms. The application relies solely on session cookies (`JSESSIONID`) for authentication, with no CSRF token validation, no `SameSite` cookie attribute, and no server-side validation of the `Origin`/`Referer` headers.

#### Root Causes Identified

| Protection Mechanism | Status | Evidence |
|---|---|---|
| CSRF Token | Absent | Form source contains only `fromAccount`, `toAccount`, `transferAmount`, `transfer` fields — no hidden anti-CSRF token |
| SameSite Cookie Attribute | Absent | `Set-Cookie: JSESSIONID=...; Path=/altoromutual; HttpOnly` — no `SameSite` directive |
| Referer/Origin Validation | Absent | Request replayed with `Referer` header stripped — server still returned "transfer success" |
| Cross-Origin PoC | Successful | Auto-submitting HTML form hosted on a different origin (`http://127.0.0.1:9000`) successfully triggered a fund transfer on the victim's authenticated session |

#### Proof of Concept

```html
<html>
  <!-- CSRF PoC - generated by Burp Suite Professional -->
  <body>
    <form action="http://127.0.0.1:8082/altoromutual/bank/doTransfer" method="POST">
      <input type="hidden" name="fromAccount" value="800003" />
      <input type="hidden" name="toAccount" value="800002" />
      <input type="hidden" name="transferAmount" value="200" />
      <input type="hidden" name="transfer" value="Transfer&#32;Money" />
      <input type="submit" value="Submit request" />
    </form>
    <script>
      history.pushState('', '', '/');
      document.forms[0].submit();
    </script>
  </body>
</html>
```

**Steps to Reproduce:**

1. Victim logs into AltoroMutual and has an active, valid `JSESSIONID` session.
2. Attacker hosts the PoC page above on a separate origin (demonstrated locally via `python3 -m http.server 9000`).
3. Victim's browser loads the attacker page (e.g. via a phishing link or embedded iframe).
4. The form auto-submits on page load via JavaScript; no user interaction required beyond loading the page.
5. The browser automatically attaches the victim's `JSESSIONID` cookie to the cross-origin POST request.
6. The server processes the request without validating any anti-CSRF control, and the transfer completes successfully — confirmed via response: `"200.0 was successfully transferred from Account 800003 into Account 800002"`.

#### Impact

An attacker can force an authenticated victim to unknowingly transfer funds between accounts simply by getting them to load a malicious web page or email — no credential theft or direct interaction with the banking interface is required. Combined with the application's lack of IDOR controls (see Authorization Testing findings), this could potentially be chained to exfiltrate funds to attacker-controlled accounts if account ownership validation is also broken.

#### Remediation

- Implement per-session, per-request CSRF tokens validated server-side on all state-changing operations.
- Set `SameSite=Lax` (minimum) or `SameSite=Strict` on session cookies.
- Validate `Origin` and `Referer` headers server-side as a defense-in-depth measure (not a sole control).
- Require re-authentication (password or MFA) for high-value sensitive operations such as fund transfers.

---

### Finding: IDOR via Client-Controlled Account Cookie

**Severity:** Critical (Provisional)

**Affected Endpoint:** `POST /altoromutual/bank/doTransfer`

**CWE:** CWE-565, CWE-639

**OWASP WSTG Reference:** WSTG-ATHZ-04

#### Description

The application stores the authenticated user's bank account
information, including account identifiers, account types,
and balances, in a client-side cookie (`AltoroAccounts`).

The cookie is Base64-encoded without apparent integrity
protection. The server appears to trust the account list
contained in this cookie instead of validating account
ownership against the authenticated user's identity.

By modifying the cookie to include another user's account
identifier, an authenticated attacker may bypass account
ownership validation and initiate unauthorized fund transfers.

This violates the fundamental access control principle
that authorization decisions must be enforced server-side
on every request, independently of client-controlled data
(OWASP Top 10 A01:2021 – Broken Access Control).

#### Evidence / Proof of Concept

**Original `AltoroAccounts` cookie (admin session, decoded):**

```
800000~Corporate~4.943318361E7|800001~Checking~3055820.44
```

**Tampered cookie (jsmith's savings account appended):**

```
800000~Corporate~4.943318361E7|800001~Checking~3055820.44|800002~Savings~12004.42
```

**HTTP Request:**

```http
POST /altoromutual/bank/doTransfer HTTP/1.1
Host: 127.0.0.1:8082
Cookie: JSESSIONID=...; AltoroAccounts=<Base64 of tampered account list>
Content-Type: application/x-www-form-urlencoded

fromAccount=800002&toAccount=800001&transferAmount=<amount>&transfer=Transfer+Money
```

**Observed Result:**

The server accepted account `800002`, which belongs to
`jsmith`, as the source account and returned a successful
transfer message for the transfer into `admin`'s account
`800001`.

Actual account balance changes and transaction records
are pending verification.

#### Impact

An authenticated attacker may bypass account-level
authorization controls and transfer funds from other
users' bank accounts into their own account, potentially
resulting in financial loss and compromising the
integrity of financial transactions.

#### Remediation

- Validate account ownership server-side against the
  authenticated user's identity on every transfer request.
- Never use client-controlled cookies as the authoritative
  source for authorization decisions.
- Reject unauthorized account operations using a
  deny-by-default approach.
- Remove unnecessary sensitive account information from
  client-side cookies.

---

### Finding: Information Disclosure via Improper Error Handling

**Severity:** Low

**Affected Endpoint:** `POST /altoromutual/bank/doTransfer`

**Affected Parameters:** `toAccount`, `transferAmount`

**CWE:** CWE-209 (Generation of Error Message Containing Sensitive Information)

**OWASP WSTG Reference:** WSTG-ERRH-02

#### Description

The application fails to properly handle invalid numeric
input. When a non-numeric value is submitted, the server
returns an HTTP 500 response containing a detailed Java
stack trace.

#### Evidence

Submitting `transferAmount=abc` triggers the following
error:

```text
java.lang.NumberFormatException: For input string: "abc"
java.lang.Double.parseDouble(Double.java:538)
java.lang.Double.valueOf(Double.java:502)
com.ibm.security.appscan.altoromutual.servlet.TransferServlet.doPost(TransferServlet.java:60)
```

#### Impact

An attacker may obtain internal implementation details,
including application class names, method names, and source
code line numbers, which could facilitate further attacks.

#### Remediation

- Validate input types and ranges before processing.
- Implement proper exception handling.
- Return generic error messages with appropriate HTTP
  status codes.
- Log detailed stack traces server-side only.


### Finding: Race Condition in Fund Transfer Leading to Double-Spending

**Severity:** Critical

**Affected Endpoint:** `POST /altoromutual/bank/doTransfer`

**CWE:** CWE-362 (Concurrent Execution using Shared Resource with Improper Synchronization — 'Race Condition'), CWE-367 (Time-of-check Time-of-use, TOCTOU Race Condition)

**OWASP WSTG Reference:** WSTG-BUSL-06 (Testing for the Circumvention of Work Flows), WSTG-BUSL-08 (Test Business Logic Data Validation — timing-based attacks)

#### Description

The `doTransfer` endpoint does not enforce atomicity between validating an account's available balance and deducting the transferred amount from it. When two identical transfer requests — each specifying an amount equal to the account's full current balance — are issued concurrently (parallel execution), both requests are independently validated against the same pre-transaction balance snapshot and both are processed as successful, rather than the second request being rejected due to insufficient funds after the first has completed.

This violates the fundamental requirement that financial transactions affecting a shared, mutable resource (account balance) must be processed atomically and serially with respect to each other (e.g., via database-level row locking, optimistic concurrency control, or transactional isolation) — a baseline expectation for any system handling monetary operations.

#### Evidence / Proof of Concept

Two identical requests were constructed in Burp Suite (Repeater "Group" / parallel send), both specifying:

```
fromAccount=800003
toAccount=800002
transferAmount=<800003's current full balance>
transfer=Transfer Money
```

Both requests were sent simultaneously via Burp's "Send group (parallel)" feature. **Both requests returned a response confirming a successful transfer**, despite the account's balance being insufficient to cover both transfers combined. Expected behavior: the first request should succeed, and the second should fail with an insufficient-funds error, since the balance after the first transfer would be zero.

#### Impact

This allows an attacker to withdraw significantly more than an account's actual available balance by sending multiple simultaneous transfer requests, effectively creating funds that do not exist and resulting in a negative or inconsistent account balance. At scale (e.g., firing N parallel requests instead of 2), this could be used to systematically drain far more value from the banking system than the attacker's account legitimately holds, representing a direct and severe financial-integrity risk — this is among the most damaging classes of logic flaws in any financial application, as it undermines the core guarantee that balances are accurately tracked and enforced.

#### Remediation

- Enforce atomicity for all balance-affecting operations using database transactions with appropriate isolation levels (e.g., `SERIALIZABLE`, or row-level locking via `SELECT ... FOR UPDATE`) so that concurrent requests against the same account are processed strictly sequentially.
- Re-validate the account's balance immediately before the deduction step, within the same atomic transaction as the deduction itself, rather than relying on a balance check performed earlier in the request lifecycle.
- Consider optimistic concurrency control (e.g., a version/row-timestamp column) as an alternative or defense-in-depth measure, rejecting a transfer if the account record has been modified since it was last read.
- Add server-side rate limiting / request deduplication (e.g., idempotency keys) on sensitive financial endpoints to reduce the practical exploitability of timing-based duplicate submissions.

---

### Finding: Potential Session Fixation Due to Missing Session ID Rotation

**Category:** Authentication & Session Management

**Scope:** Application-Level

**CWE:** CWE-384 — Session Fixation

**Affected Component:** Session Management

**Validation Endpoint:** /altoromutual/bank/showAccount

**Status:** Missing Session ID Rotation Confirmed;
Exploitability Pending Validation

**Severity:** TBD

#### Description
The application does not regenerate the JSESSIONID
upon successful authentication. Additionally, the same
session ID regains authenticated access after logout
and subsequent re-authentication.

#### Impact
A previously known or compromised session ID may
regain authenticated access, introducing potential
session fixation and session hijacking risks.

#### Remediation
- Regenerate the session ID upon successful authentication.
- Regenerate the session ID upon privilege changes.
- Invalidate the server-side session upon logout.
- Ensure previously issued session IDs cannot regain
  authenticated access.

---

### Finding: Broken Object-Level Authorization (IDOR) Leading to Unauthorized Bank Account Access

**Severity:** High

**Affected Endpoint:** `GET /altoromutual/bank/showAccount`

**CWE:** CWE-639 (Authorization Bypass Through User-Controlled Key), CWE-863 (Incorrect Authorization)

**OWASP WSTG Reference:** WSTG-ATHZ-04 (Testing for Insecure Direct Object References), WSTG-ATHZ-02 (Testing for Bypassing Authorization Schema)

**OWASP API Security Top 10:** API1:2023 — Broken Object Level Authorization (BOLA)

#### Description

The `showAccount` endpoint fails to enforce proper object-level authorization when retrieving bank account information. Although the endpoint requires an authenticated session, it does not adequately verify whether the authenticated user is authorized to access the bank account specified by the user-controlled `listAccounts` parameter.

By modifying the account identifier in the request, an authenticated user can retrieve bank account information belonging to other users, including accounts owned by an administrator, without modifying the original `AltoroAccounts` cookie or the authenticated `JSESSIONID`.

This violates the fundamental access control requirement that authentication alone must not grant unrestricted access to application resources. Every request involving a protected resource must be subject to server-side authorization checks based on the authenticated user's identity, resource ownership, and assigned permissions.

#### Evidence / Proof of Concept

Authorization testing was performed using three authenticated user accounts: `jsmith`, `sspeed`, and `admin`.

A legitimate request to retrieve bank account information was intercepted using Burp Suite and sent to Repeater:

```http
GET /altoromutual/bank/showAccount?listAccounts=<authorized_account_id> HTTP/1.1
Host: 127.0.0.1:8082
Cookie: JSESSIONID=<valid_session_token>; AltoroAccounts=<original_cookie_value>
```

The `listAccounts` parameter was subsequently replaced with an account identifier belonging to another user:

```http
GET /altoromutual/bank/showAccount?listAccounts=<unauthorized_account_id> HTTP/1.1
Host: 127.0.0.1:8082
Cookie: JSESSIONID=<valid_session_token>; AltoroAccounts=<original_cookie_value>
```

Both the authenticated `JSESSIONID` and the original `AltoroAccounts` cookie remained unchanged throughout the test.

The following results were observed:

| Test Case | Testing Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Authorized Access | jsmith → jsmith's Account | Granted | Granted | Pass |
| Authorized Access | sspeed → sspeed's Account | Granted | Granted | Pass |
| Horizontal Privilege Escalation | jsmith → sspeed's Account | Denied | Granted | Fail |
| Horizontal Privilege Escalation | sspeed → jsmith's Account | Denied | Granted | Fail |
| Cross-Role Unauthorized Access | sspeed → admin's Account | Denied | Granted | Fail |

**The application returned unauthorized bank account information without requiring any modification to the original session or account-related cookies.**

Expected behavior: the server should verify whether the authenticated user is authorized to access the requested bank account and reject unauthorized requests without disclosing any protected account information.

#### Impact

An authenticated user can bypass object-level access restrictions and retrieve sensitive financial information belonging to other users by manipulating the account identifier supplied to the `showAccount` endpoint.

This vulnerability compromises the confidentiality of customer financial data and undermines the isolation between individual user accounts.

Potential consequences include:

- Unauthorized disclosure of bank account information and associated financial data.
- Horizontal privilege escalation between users with equivalent privileges.
- Unauthorized access to accounts belonging to users with higher privilege levels.
- Potential large-scale disclosure of customer financial information through account identifier enumeration.
- Increased privacy, regulatory, and compliance risks for financial applications.

The vulnerability requires only a valid authenticated session and knowledge of a target account identifier. No session hijacking, cookie tampering, or administrator privileges are required.

#### Remediation

**Required Fix**

- Enforce server-side object-level authorization for every
  request to the `showAccount` endpoint. Verify that the
  authenticated user owns the requested bank account or
  has been explicitly granted permission to access it.
- Derive user identity and permissions from trusted
  server-side data rather than client-controlled
  parameters or cookies.

**Recommended Security Improvements**

- Consider implementing a centralized, deny-by-default
  authorization mechanism or authorization-scoped
  database queries.
- Reject unauthorized requests with an appropriate
  HTTP response, such as `403 Forbidden` or
  `404 Not Found`, without disclosing protected data.

**Regression Testing**

- Add automated authorization regression tests covering
  cross-user access, cross-role access, and client-side
  authorization data manipulation.

---

## 9. Remediation Roadmap

| Priority | Finding ID | Recommended Action | Suggested Owner | Target Timeline |
|---|---|---|---|---|
| | | | | |

## 10. Conclusion

[Summarize confirmed risks, assessment limitations, remediation priorities, and recommended retesting. Avoid claiming the application is secure solely because no finding was observed.]

## 11. Appendices

### Appendix A: Draft Finding Tracker (Internal Only)

<!-- Remove this internal section from the final client-facing or public portfolio report, or explicitly disclose unresolved items as limitations where relevant. -->

| Candidate ID | Potential Finding | Environment | Validation Status | Next Validation Step | Evidence |
|---|---|---|---|---|---|
| CAND-001 | | | Pending Validation | | |

### Appendix B: Endpoint Inventory

[Link to sanitized endpoint inventory or include a summary.]

### Appendix C: Evidence Index

| Evidence ID | Finding ID | Environment | Date | File / Location | Description |
|---|---|---|---|---|---|
| | | | | | |

### Appendix D: References

- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE CWE](https://cwe.mitre.org/)
- [FIRST CVSS v4.0](https://www.first.org/cvss/v4.0/)

<!-- Before publishing, remove credentials, session tokens, personal data, unnecessary raw logs, and internal-only notes. -->

---

**End of Report**
