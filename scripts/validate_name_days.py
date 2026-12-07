#!/usr/bin/env python3
"""Run all language/name-day validators and regression tests offline."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATORS = (
    "validate_languages.py",
    "validate_french_name_days.py",
    "validate_english_name_days.py",
    "validate_german_name_days.py",
    "validate_spanish_name_days.py",
    "validate_italian_name_days.py",
    "validate_portuguese_name_days.py",
    "validate_polish_name_days.py",
    "validate_romanian_name_days.py",
)


def main() -> int:
    commands = [
        [sys.executable, str(ROOT / "scripts" / validator)]
        for validator in VALIDATORS
    ]
    commands.append([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"])
    failed = False
    for command in commands:
        result = subprocess.run(command, cwd=ROOT, check=False)
        failed = result.returncode != 0 or failed
    if failed:
        print("Name-day validation failed.", flush=True)
        return 1
    print("All language calendars and regression tests passed.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
