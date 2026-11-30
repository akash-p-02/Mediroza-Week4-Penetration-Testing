#!/usr/bin/env python3
from pathlib import Path
import hashlib
root = Path(__file__).resolve().parents[1]
out = root / "SHA256SUMS.txt"
lines = []
for path in sorted(root.rglob("*")):
    if path.is_file() and path != out and ".git" not in path.parts:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        lines.append(f"{digest}  {path.relative_to(root).as_posix()}")
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Wrote {len(lines)} SHA-256 entries to {out}")
