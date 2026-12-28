#!/usr/bin/env python3
"""Check a course week folder for required files and obvious secret leaks.

This script does not run lessons, tests, or source verification.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED = [
    "README.md",
    "lecture.md",
    "requirements.txt",
    "acceptance.md",
    "sources.md",
]
REQUIRED_DIRS = ["src", "tests"]
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{16,}"),
    re.compile(r"api[_-]?key\s*=\s*['\"][^'\"]+['\"]", re.IGNORECASE),
    re.compile(r"OPENAI_API_KEY\s*=\s*['\"][^'\"]+['\"]"),
]


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python check_course_week.py <week-dir>")
        return 2

    week_dir = Path(sys.argv[1])
    errors: list[str] = []

    if not week_dir.is_dir():
        print(f"missing directory: {week_dir}")
        return 1

    for name in REQUIRED:
        if not (week_dir / name).is_file():
            errors.append(f"missing file: {name}")

    for name in REQUIRED_DIRS:
        if not (week_dir / name).is_dir():
            errors.append(f"missing directory: {name}")

    for path in week_dir.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".py", ".txt", ".env", ".toml", ".yml", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"possible secret in {path.relative_to(week_dir)}")
                break

    sources = week_dir / "sources.md"
    if sources.is_file():
        source_text = sources.read_text(encoding="utf-8", errors="replace")
        if "需确认" in source_text and "必做" in source_text:
            errors.append("sources.md mentions 需确认 and 必做; verify required steps do not depend on unconfirmed facts")

    if errors:
        print("FAIL")
        for item in errors:
            print(f"- {item}")
        return 1

    print("PASS")
    print("structure and secret scan only; still run lessons, tests, and source checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
