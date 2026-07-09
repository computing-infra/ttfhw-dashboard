#!/usr/bin/env python3
"""Reject secret-like values exposed through NEXT_PUBLIC_* variables."""

from __future__ import annotations

import re
import sys
from pathlib import Path


NEXT_PUBLIC_SECRET = re.compile(
    r"NEXT_PUBLIC_[A-Z0-9_]*(?:TOKEN|SECRET|PASSWORD|PASSWD|API_KEY|PRIVATE_KEY)[A-Z0-9_]*",
)

SECRET_ASSIGNMENT = re.compile(
    r"NEXT_PUBLIC_[A-Z0-9_]+\s*[:=]\s*['\"]?[^'\"\s]{16,}"
)

SKIP_SUFFIXES = {".md", ".mdx", ".txt"}


def scan(path: Path) -> list[str]:
    if path.suffix.lower() in SKIP_SUFFIXES:
        return []

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return []

    findings: list[str] = []
    for pattern in (NEXT_PUBLIC_SECRET, SECRET_ASSIGNMENT):
        findings.extend(match.group(0) for match in pattern.finditer(text))
    return findings


def main(argv: list[str]) -> int:
    failed = False
    for raw in argv:
        path = Path(raw)
        if not path.exists() or path.is_dir():
            continue
        findings = scan(path)
        if findings:
            failed = True
            print(f"{path}: NEXT_PUBLIC_* must not expose secret-like values")
            for finding in findings:
                print(f"  - {finding}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
