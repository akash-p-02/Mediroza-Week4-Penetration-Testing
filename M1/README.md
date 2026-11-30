# M1 — Initial Access and Authentication Testing

## Objective
Assess the authentication boundary of the Mediroza patient portal in the supplied training environment and document the observed access-control behaviour.

## User-observed workflow
- Burp Suite was used to inspect HTTP requests associated with the patient login workflow.
- The user supplied screenshots showing the portal report listing after authentication.
- The conversation also documents a separate local synthetic PHP/MariaDB authentication lab (`127.0.0.1/mediroza_lab`) used to understand prepared statements, password hashing and session handling.
- A reference archive contains a prior login-bypass proof screenshot. It is retained only as **reference evidence**, not represented as a screenshot captured by the current analyst.

## Technical interpretation
A login bypass is consistent with SQL injection when user-controlled input changes the structure of an authentication query. The supplied reference material describes a comment-based username payload. This repository does not reproduce a live payload or include session cookies. Validate the behaviour only in the authorized training environment.

## Defensive observations
- Use parameterized SQL queries for all authentication lookups.
- Store passwords using a modern password-hashing API such as PHP `password_hash()` with `password_verify()`.
- Regenerate session identifiers after successful authentication.
- Apply generic login failure messages, rate limits and monitoring.
- Enforce server-side authorization on every portal and report endpoint.

## Evidence
See `evidence/` and `../docs/EVIDENCE_INDEX.csv`. Request bodies, cookies and session material are redacted.
