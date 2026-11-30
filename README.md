# Mediroza Week 4 â€” Security Assessment Repository

**Prepared by:** Akash P.
**Engagement:** Networkwalks Week 4 training exercise
**Status:** Reconstructed from user-supplied screenshots and a supplied reference archive
**Date:** 30 November 2026

> **Important provenance note:** This repository intentionally distinguishes current-conversation evidence from material inherited from `Mediroza_Week4_Only(1).zip`. Reference-derived scans, M1/M3 screenshots and aggregate M3 statistics are not represented as newly captured work by the current analyst. The supplied archive's original analyst attribution has not been reused. Written authorization was not independently reviewed.

## Repository structure

```text
week4/
â”œâ”€â”€ README.md
â”œâ”€â”€ Recon/                  # Reference reconnaissance text outputs + provenance note
â”œâ”€â”€ M1/                     # Authentication / portal workflow notes and evidence
â”œâ”€â”€ M2/                     # PDF password assessment notes and redacted evidence
â”œâ”€â”€ M3/                     # Aggregate exposure analysis; no raw SQL dump or row-level PII
â”œâ”€â”€ M4_Report/              # Markdown, PDF, DOCX, evidence register and embedded images
â”œâ”€â”€ Screenshots/            # Redacted screenshot set
â”œâ”€â”€ docs/                   # Evidence index and report notes
â””â”€â”€ scripts/                # SHA-256 manifest generator
```

## Assessment milestones

### Reconnaissance
The supplied reference outputs report DNS A record `199.188.201.16`, ports 80/443 open with HAProxy identified at the edge, and LiteSpeed-related web responses. These files are retained as reference material. Replace them with your own timestamped output if claiming independent execution.

### M1 â€” Authentication and portal access
Current-conversation screenshots show Burp Suite request inspection, a portal report listing and a local synthetic PHP/MariaDB authentication lab. The reference archive includes additional login-bypass evidence. Request bodies, cookies and session material are redacted.

### M2 â€” PDF password assessment
Current-conversation screenshots show PDF hash extraction, dictionary-attack results, John the Ripper output and three opened sample PDFs. Recovered passwords, crackable hashes, unredacted documents and patient details are excluded.

### M3 â€” Database backup exposure
The supplied reference archive describes a publicly accessible database backup and includes aggregate payroll/shareholder analysis. The raw SQL dump and row-level employee/shareholder data are deliberately excluded. Aggregate values are reference-derived and not independently recalculated in this package.

### M4 â€” Reporting
`M4_Report/` contains a detailed Markdown report, editable DOCX, print-ready PDF, Excel evidence register, summary and missing-evidence checklist.

## Key findings (provisional)
- F-01: Patient portal authentication bypass / SQL injection described by reference material; root cause requires independent validation.
- F-02: Weak PDF password protection demonstrated by current-conversation screenshots.
- F-03: Publicly accessible database backup described by reference material; current reachability requires validation.
- F-04: Sensitive employee/shareholder information exposure described by reference aggregate analysis.

Severity labels are provisional. The report does not claim independently validated CVSS scores.

## Safety and publication
This is a training repository. Before public publication:
- Do not add original patient PDFs, recovered passwords, raw crackable hashes, session cookies or tokens.
- Do not add the raw SQL dump, employee details, national IDs, phone numbers, personal email addresses or shareholder rows.
- Keep original evidence in a private approved lab workspace.
- Replace reference-derived evidence with your own captures where required.
- Verify authorization and scope before any testing against a network target.

## Deliverables
- `M4_Report/Mediroza_Week4_Report_Akash.pdf`
- `M4_Report/Mediroza_Week4_Report_Akash.docx`
- `M4_Report/Mediroza_Week4_Report_Akash.md`
- `M4_Report/Evidence_Register.xlsx`
- `M4_Report/Missing_Evidence_Checklist.txt`
- `M4_Report/Report_Summary.txt`

## Integrity
`SHA256SUMS.txt` contains hashes for generated repository files. Re-run `python scripts/sha256_manifest.py` after any change.
