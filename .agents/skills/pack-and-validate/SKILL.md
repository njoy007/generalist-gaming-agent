---
name: pack-and-validate
description: Package agent artifacts into timestamped archives in submissions/releases/ with SHA256 checksums.
---

# Pack and Validate

1. Run `python scripts/package_submission.py --source <path-to-agent-dir>` to create a timestamped `.zip` in `submissions/releases/` and generate a `.sha256` checksum.
2. Verify the archive contents exclude `data/`, `__pycache__/`, and scratch files.
3. Log the release artifact in `submissions/description.md`.
