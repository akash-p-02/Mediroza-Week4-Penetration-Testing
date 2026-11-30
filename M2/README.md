# M2 — PDF Encryption Assessment and Offline Password Recovery

## Objective
Evaluate the password protection applied to the three downloadable training PDFs, extract PDF hashes for offline assessment, and verify whether weak passwords could be recovered.

## Tools and workflow recorded
- PDF hash extraction using `pdf2john.pl` / compatible PDF hash extraction.
- Offline dictionary testing with John the Ripper and a local wordlist.
- Verification by opening the corresponding PDF with the recovered password.
- Metadata inspection with ExifTool.

## Observed outcomes
- The supplied reference material identifies PDF Standard Security, Revision 3, 128-bit encryption for the sample files.
- User screenshots document hash extraction, dictionary-attack results and successful opening of three report PDFs.
- Screenshots have been redacted to avoid publishing recovered passwords, patient identifiers or clinical results.
- The supplied reference metadata indicates an internal comment in one report referring to a database backup under `/old`. This is recorded as a lead requiring separate validation, not proof that the current user independently discovered it.

## Security interpretation
PDF encryption does not compensate for weak, reused or predictable passwords. A strong PDF cipher can still be undermined by weak password selection and offline guessing.

## Recommendations
- Avoid relying on PDF passwords as the only access-control boundary for sensitive records.
- Use authenticated, access-controlled document delivery.
- Generate unique high-entropy passphrases where encryption is required.
- Strip internal author comments and operational metadata before distribution.
- Log report access and monitor unusual bulk downloads.

## Public-repository handling
Raw hashes, recovered passwords and decrypted patient PDFs are intentionally excluded. Retain originals only in the private, approved lab workspace.
