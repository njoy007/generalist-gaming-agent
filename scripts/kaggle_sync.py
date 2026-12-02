"""Kaggle CLI automation for generalist-gaming-agent."""

import argparse
import subprocess
import sys
from pathlib import Path

COMPETITION = "generalist-gaming-agent"
DATA_DIR = Path("data")


def run_cmd(cmd: list[str]) -> int:
    """Run a shell command and stream output."""
    print(f"$ {' '.join(cmd)}")
    result = subprocess.run(cmd, check=False)
    return result.returncode


def check_status() -> None:
    """Check recent Kaggle submissions and competition files."""
    run_cmd(["kaggle", "competitions", "submissions", "-c", COMPETITION])


def download_data() -> None:
    """Download competition files into data/."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    rc = run_cmd(["kaggle", "competitions", "download", "-c", COMPETITION, "-p", str(DATA_DIR)])
    if rc != 0:
        sys.exit(rc)
    print(f"Downloaded competition files to {DATA_DIR}/")


def main() -> None:
    parser = argparse.ArgumentParser(description="Kaggle sync utility for generalist-gaming-agent")
    parser.add_argument("--status", action="store_true", help="Check submission status")
    parser.add_argument("--download", action="store_true", help="Download competition files to data/")
    args = parser.parse_args()

    if args.status:
        check_status()
    if args.download:
        download_data()
    if not (args.status or args.download):
        parser.print_help()


if __name__ == "__main__":
    main()
