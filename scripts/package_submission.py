"""Package agent artifacts into timestamped archives with SHA256 checksums."""

import argparse
import hashlib
import zipfile
from datetime import datetime
from pathlib import Path

RELEASES_DIR = Path("submissions/releases")
EXCLUDED_PARTS = {"__pycache__", ".git", ".venv", "data", "submissions"}


def sha256_file(path: Path) -> str:
    """Compute SHA256 hex digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def package_source(source_dir: Path, tag: str) -> Path:
    """Zip source_dir into submissions/releases/ and write a .sha256 file."""
    if not source_dir.exists():
        raise FileNotFoundError(f"Source directory not found: {source_dir}")

    RELEASES_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_path = RELEASES_DIR / f"{tag}_{ts}.zip"

    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for item in source_dir.rglob("*"):
            if item.is_dir() or any(part in EXCLUDED_PARTS for part in item.parts):
                continue
            zf.write(item, item.relative_to(source_dir))

    digest = sha256_file(archive_path)
    checksum_path = archive_path.with_suffix(".zip.sha256")
    checksum_path.write_text(f"{digest}  {archive_path.name}\n", encoding="utf-8")
    print(f"Created {archive_path} (SHA256: {digest})")
    return archive_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Package submission artifacts")
    parser.add_argument("--source", type=Path, required=True, help="Directory to package")
    parser.add_argument("--tag", default="agent_release", help="Release tag prefix")
    args = parser.parse_args()
    package_source(args.source, args.tag)


if __name__ == "__main__":
    main()
