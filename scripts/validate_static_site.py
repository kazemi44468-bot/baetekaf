#!/usr/bin/env python3
"""Lightweight validation for the static website."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = sorted(ROOT.glob("*.html"))
ASSET_RE = re.compile(r'''(?:href|src)=["']([^"']+)["']''')


def is_local_asset(value: str) -> bool:
    return not (
        value.startswith(("http://", "https://", "mailto:", "tel:", "#"))
        or value == ""
        or value.startswith("/")
    )


def main() -> int:
    errors: list[str] = []
    for html in HTML_FILES:
        text = html.read_text(encoding="utf-8")
        if 'lang="fa"' not in text:
            errors.append(f"{html.name}: missing lang=fa")
        if 'name="viewport"' not in text:
            errors.append(f"{html.name}: missing viewport meta tag")
        for asset in ASSET_RE.findall(text):
            if is_local_asset(asset) and not (ROOT / asset).exists():
                errors.append(f"{html.name}: missing local asset {asset}")
    if errors:
        print("Static validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validated {len(HTML_FILES)} HTML files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
