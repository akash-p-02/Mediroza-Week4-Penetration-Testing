# Mediroza General Hospital â€” Week 4 Security Assessment
**Prepared by:** Akash P.
**Assessment:** Networkwalks Week 4 training exercise
**Document status:** Reconstructed report; mixed user-supplied and reference-derived evidence
**Date prepared:** 30 November 2026

> **Provenance notice:** This report is reconstructed from the current conversation and the supplied `Mediroza_Week4_Only(1).zip`. It does not claim that reference-derived scans, M1/M3 findings or screenshots were independently captured by Akash P. Written authorization was not independently reviewed. Sensitive patient-like, credential and row-level data have been excluded.

## Executive Summary

### Purpose
This report consolidates the Week 4 Mediroza training assessment material supplied in the conversation and the reference archive. It documents reconnaissance, authentication testing, PDF password assessment, database-backup exposure analysis and remediation. The package distinguishes user-supplied screenshots from reference-archive evidence.

### Overall assessment
The reference material describes a chained confidentiality risk: weak authentication controls may expose patient report downloads; weak PDF passwords may permit offline recovery; and a publicly accessible database backup may expose personnel and ownership information. The current user's screenshots support parts of the portal and PDF workflow. Some M1/M3 and reconnaissance details originate from the supplied reference archive and are explicitly labelled as such.

### Important limitation
This is a reconstructed training report, not an independent certification or a claim that every test was repeated by the current analyst. The reference archive identifies another analyst as its original author; that attribution has been removed from this version. The engagement authorization document itself was not provided for independent review.

## Engagement Overview

### Target and context
Mediroza General Hospital, represented in the supplied materials by `medirozahospital.com`, is the assessment target. The work is framed as a Networkwalks Week 4 cybersecurity training exercise. The user also created and tested a separate local synthetic PHP/MariaDB authentication lab at `127.0.0.1/mediroza_lab`. These environments must not be conflated.

### Assessment objectives
Review the exposed attack surface; assess patient-portal authentication; assess the strength of PDF password protection; review metadata leakage; evaluate the exposure risk of database backups; and produce actionable remediation guidance.

### Methodology
The report uses a structured penetration-testing workflow: reconnaissance, application mapping, controlled validation, offline document assessment, evidence review, impact analysis and remediation. OWASP Top 10 concepts and PTES-style phases are used as organizing references, not as a claim of formal certification.

## Scope, Authorization and Safety

### Scope
The supplied evidence concerns the Mediroza web portal, patient login and report listing, PDF documents, and a database-backup location described in the reference archive. The local `mediroza_lab` application is a separate synthetic testbed used to practice secure PHP authentication.

### Authorization status
The user stated in the conversation that the environment is a dummy training environment intended for practice. The underlying written rules of engagement or client authorization letter were not included in the files available for this reconstruction. Accordingly, this report records the user's statement and does not fabricate signatures, approval dates or authorization documents.

### Boundaries
No denial-of-service activity, destructive database modification, lateral movement or access to unrelated systems is documented in this package. Raw patient-like records, credentials, session cookies, recovered passwords and full SQL dumps are excluded from the public repository.

## Reconnaissance

### DNS
The supplied reference output records an A record for `medirozahospital.com` resolving to `199.188.201.16`. The output timestamp is 24 November 2026. This is reference-derived evidence.

### Network services
The reference Nmap output reports TCP 80 and 443 open and identifies HAProxy as an HTTP proxy/load-balancer service. The result is limited to the scanned ports and should not be generalized to the entire host.

### Web technology
The reference WhatWeb output reports LiteSpeed-related technology and HTTP 403 for a direct root request. The supplied header output reports HTTP/2 and a LiteSpeed server header.

### Interpretation
A 403 response at the root does not establish that all application paths are protected. Individual application routes must be assessed separately. Reverse-proxy and origin-server fingerprints should be treated as observations, not definitive architecture proof.

## M1 â€” Authentication and Portal Access

### Observed workflow
The conversation includes Burp Suite HTTP-history screenshots associated with the patient portal, a portal report-list screenshot and screenshots from a separate local synthetic authentication lab. The reference archive includes login-bypass and authenticated-portal screenshots. The latter are reference evidence and are not attributed to the current analyst.

### Vulnerability hypothesis
The reference report describes SQL injection in a patient-login username parameter, resulting in authentication bypass. The user-provided Burp screenshots show request inspection and portal navigation, but do not by themselves prove the exact server-side query or vulnerability root cause. A definitive finding requires a reproducible, authorized test and server-side code review.

### Local lab learning
The user created a local PHP/MariaDB lab with a parameterized authentication query and `password_verify()`. A separate vulnerable demonstration table was created to compare secure and insecure authentication behaviour. This local exercise is training evidence and is not proof of the production-like target's implementation.

### Impact
If an unauthenticated user can bypass patient authentication, the user may gain access to protected portal functions and report downloads. The potential impact includes disclosure of confidential health information.

### Remediation
Use prepared statements for every database query; hash passwords with Argon2id or bcrypt using current platform defaults; verify hashes using the password API; regenerate session IDs after authentication; apply server-side role and ownership checks to every report request; rate-limit login attempts; and log anomalous authentication patterns.

## M2 â€” PDF Password Assessment

### Workflow
The user supplied screenshots showing PDF hash extraction, dictionary-attack output, John the Ripper terminal output and three decrypted report views. The screenshots have been redacted for public distribution.

### Reference format
The supplied reference material describes PDF Standard Security Revision 3 with 128-bit encryption. The hash format and encryption details should be confirmed against each original PDF before being treated as independently verified.

### Outcome
The screenshots show successful recovery outcomes for the sample PDFs. Recovered password strings are intentionally not reproduced in this report or repository.

### Security interpretation
Offline password guessing is possible when a PDF password hash can be extracted. Password strength is therefore a critical control. Encryption strength alone does not prevent dictionary attacks against weak passwords.

### Remediation
Use authenticated document portals rather than treating a PDF password as the only access control. If PDF encryption is required, use modern supported encryption settings, unique high-entropy passphrases, secure out-of-band delivery, and metadata sanitization. Avoid passwords drawn from common wordlists.

## M2 â€” Metadata Review

### Observation
The reference archive contains ExifTool output for three sample PDFs. One reference record includes an internal comment indicating that a database backup had been moved to `/old` before a site migration.

### Interpretation
Metadata can expose internal usernames, software versions, file paths, comments and operational details. In this case the comment is a lead that may direct further investigation, but the provenance is the supplied reference archive.

### Remediation
Remove comments and unnecessary metadata from generated PDFs. Add automated metadata checks to the document publication pipeline and review files before external distribution.

## M3 â€” Database Backup Exposure

### Observation
The supplied reference archive describes a MySQL dump named `mediroza_db_backup_2019.sql` located under an `/old` web directory and provides a screenshot, file metadata and aggregate analysis outputs. This package preserves only the screenshot as reference evidence and aggregate statistics; it does not include the raw dump or row-level records.

### Aggregate data summary
The reference analysis reports 30 employee records, ZAR 2,027,000 in total monthly payroll, ZAR 67,566.67 average monthly salary, 10 shareholders and 1,000,000 shares in total. The share-class summary reports 88% ordinary shares and 12% preferential shares. These figures are reference-derived and have not been independently recalculated here.

### Risk
A database backup in a publicly served directory can bypass application authentication entirely. Historical backups may still contain personal, payroll, authentication or ownership data and should be treated as sensitive.

### Remediation
Remove backups from the web root; store them in private object storage or protected backup infrastructure; deny public access at the web-server and storage layers; encrypt backups; restrict retrieval to named operators; rotate exposed credentials; and review logs for prior access.

## Consolidated Findings

### F-01 â€” Authentication bypass / SQL injection (potentially Critical)
The reference report describes an authentication bypass in the patient login route. User screenshots show portal request inspection and a report listing, but do not independently establish the precise SQL injection root cause. Validate in the approved testbed and preserve a clean request/response pair. Fix with parameterized queries and access-control tests.

### F-02 â€” Weak PDF password protection (High)
User screenshots show successful offline password-recovery outcomes against the sample PDFs. This demonstrates weak password selection in the training samples. Replace predictable passwords and avoid relying on PDF encryption as the sole access-control mechanism.

### F-03 â€” Public database backup exposure (potentially Critical)
The reference archive describes an unauthenticated backup under `/old`. The screenshot and analysis are reference-derived. Confirm current reachability in the approved environment; remove public backups and add storage controls.

### F-04 â€” Sensitive employee/shareholder data exposure (High)
The reference archive's aggregate analysis describes personnel, payroll and ownership data in the backup. Row-level data is excluded from this package. Restrict access to backups and apply data minimization and retention controls.

## Risk and Impact

### Confidentiality
The described chain may expose patient reports, employee information, payroll and shareholder data. This is the primary risk evidenced by the materials.

### Integrity
An authentication bypass could expose privileged functions. No destructive modification or data tampering is documented in the supplied evidence.

### Availability
No availability testing or denial-of-service activity is documented. Availability impact is therefore not assessed.

### Severity caveat
The reference report includes CVSS values. This reconstruction does not present those values as independently validated because the exact vulnerability conditions, exploitability metrics and current target state were not fully re-tested. Severity labels in the findings are provisional.

## Remediation Roadmap

### Immediate
Remove public database backups; invalidate exposed download links; review access logs; restrict report access by authenticated user and report ownership; and rotate any credentials found in exposed backups.

### Short term
Fix SQL injection with parameterized queries; enforce strong password hashing; implement login throttling and monitoring; and remove PDF metadata comments.

### Medium term
Move document storage outside the web root; implement signed, short-lived download links; encrypt backups; enforce least privilege; and add automated security tests to CI/CD.

### Ongoing
Perform periodic access-control testing, backup exposure reviews, dependency patching, log monitoring and evidence retention reviews.

## Evidence Handling and Provenance

### User-supplied evidence
The M1 Burp screenshots, portal screenshots, M2 hash extraction, password-recovery and unlocked-report screenshots were supplied in the current conversation. They have been copied into this repository and redacted.

### Reference evidence
Reconnaissance outputs, selected M1/M3 screenshots, the detailed original report and M3 aggregate analysis were taken from the supplied `Mediroza_Week4_Only(1).zip`. They are explicitly identified as reference-derived.

### Redaction
Session cookies, request bodies, recovered passwords, patient demographics, clinical values, raw hashes, employee rows and shareholder details are not included in the public-safe package.

### Integrity
A SHA-256 manifest is included for the generated repository files. It proves file integrity after packaging, not the authenticity of the original observations.

## Conclusion

### Summary
The supplied materials describe a plausible multi-stage confidentiality failure involving portal authentication, weak PDF passwords, metadata leakage and an exposed database backup. The strongest directly user-supplied evidence in this conversation concerns Burp request inspection, portal report listing and PDF password-recovery workflow. Reconnaissance and M3 detail are reference-derived.

### Next validation
Before submitting as an independently performed assessment, replace reference-derived reconnaissance and M3 evidence with your own timestamped captures, confirm the current scope and authorization, and ensure all screenshots are from the approved training environment.

## Appendix A â€” Evidence Index

See `../docs/EVIDENCE_INDEX.csv` for file paths, descriptions and provenance.

## Appendix B â€” Tooling noted in supplied materials

- Burp Suite Community Edition
- Nmap
- dig
- WhatWeb
- curl
- `pdf2john.pl` / PDF hash extraction
- John the Ripper
- ExifTool
- MariaDB / MySQL (local synthetic lab)
- PHP / PDO
