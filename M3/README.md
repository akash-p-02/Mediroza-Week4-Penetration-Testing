# M3 — Database Backup Exposure and Data-Exposure Analysis

## Objective
Assess the risk associated with a database backup reportedly accessible through a web-served `/old` location, and summarize the data categories represented in the supplied training dataset.

## Evidence provenance
The reference archive includes an exposed-backup screenshot, SQL dump, database analysis outputs and aggregate statistics. These are retained as reference-derived materials. The current package deliberately excludes the raw SQL dump and row-level staff/shareholder records.

## Aggregate findings in the supplied reference data
- 30 employee records were represented in the dataset.
- Reported monthly payroll total: ZAR 2,027,000.
- Reported average monthly salary: ZAR 67,566.67.
- Reported minimum and maximum monthly salaries: ZAR 19,000 and ZAR 160,000.
- 10 shareholder records represented 1,000,000 total shares.
- Reported distribution: 88% ordinary shares and 12% preferential shares.

These are aggregate values copied from the supplied reference archive; they are not independently re-derived in this reconstructed package.

## Risk
A database dump stored beneath a public web root may be retrievable without application authentication. If the dump contains personal, payroll or ownership information, the resulting confidentiality impact can be substantial.

## Recommendations
- Store backups outside the web root and deny public access at the storage layer.
- Encrypt backup files at rest and protect keys separately.
- Apply least-privilege access to backup creation and retrieval.
- Maintain retention and deletion controls for obsolete backups.
- Review access logs for historical download activity.
- Treat old backups as sensitive until securely destroyed.

## Excluded files
The original SQL dump, full employee salary details, shareholder details, row-level identifiers and backup hashes are excluded from this public-safe repository. They should remain in the private lab workspace.
