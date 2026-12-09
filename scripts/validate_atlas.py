#!/usr/bin/env python3
"""Deterministic validator for Sisley Atlas Alizes (index.html)."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"
MAX_BYTES = 50 * 1024 * 1024  # 50 MB repo limit


def main() -> int:
    errors: list[str] = []

    if not INDEX_HTML.exists():
        print(f"FAIL: missing {INDEX_HTML}")
        return 1

    size = INDEX_HTML.stat().st_size
    if size > MAX_BYTES:
        errors.append(f"index.html exceeds 50 MB ({size} bytes)")

    html = INDEX_HTML.read_text(encoding="utf-8")

    # 1. JS syntax check via node
    scripts = re.findall(r"<script>([\s\S]*?)</script>", html)
    if not scripts:
        errors.append("No inline <script> block found")
    else:
        main_js = scripts[-1]
        proc = subprocess.run(
            ["node", "-e", "const fs=require('fs'); new Function(fs.readFileSync(0,'utf8'));"],
            input=main_js,
            text=True,
            capture_output=True,
        )
        if proc.returncode != 0:
            errors.append(f"JS syntax error: {proc.stderr.strip()}")

        # 2. Check every getElementById(...) exists in HTML
        ids_in_html = set(re.findall(r'\bid="([^"]+)"', html))
        missing_ids = sorted(
            {m for m in re.findall(r'getElementById\("([^"]+)"\)', main_js) if m not in ids_in_html}
        )
        if missing_ids:
            errors.append(f"Missing DOM IDs referenced in JS: {missing_ids}")

    # 3. Zero serif fonts anywhere (excluding sans-serif)
    serif_re = re.compile(r"\bserif\b|Georgia|Playfair|Cormorant|Times New Roman|Garamond", re.I)
    for lineno, line in enumerate(html.splitlines(), 1):
        cleaned = re.sub(r"sans-serif", "", line, flags=re.I)
        if serif_re.search(cleaned):
            errors.append(f"Forbidden serif font reference at line {lineno}: {line.strip()[:100]}")

    # 4. Zero em dashes in published UI copy
    em_count = html.count("\u2014")
    if em_count > 0:
        errors.append(f"Found {em_count} em dash character(s) in index.html")

    # 5. Zero vh units in <style>
    style_match = re.search(r"<style>([\s\S]*?)</style>", html)
    if style_match:
        vh_hits = re.findall(r"\d+vh\b", style_match.group(1))
        if vh_hits:
            errors.append(f"Forbidden vh CSS units found: {vh_hits}")

    # 6. Zero visible 'White Space' / 'white-space' copy (ignore CSS white-space property and JS comments)
    for lineno, line in enumerate(html.splitlines(), 1):
        if re.search(r"white[\s-]space", line, re.I):
            if re.search(r"white-space\s*:\s*(nowrap|pre|normal|pre-wrap)", line):
                continue
            if re.match(r"^\s*//", line):
                continue
            if "//" in line and re.search(r"white[\s-]space", line.split("//", 1)[1], re.I) and not re.search(r"white[\s-]space", line.split("//", 1)[0], re.I):
                continue
            errors.append(f"Visible 'white space' text at line {lineno}: {line.strip()[:100]}")

    # 7. Official Sisley Paris SVG symbols & favicon present
    for required in ('id="sisley-wordmark"', 'id="sisley-monogram"', 'rel="icon"', "Sisley Atlas Aliz"):
        if required not in html:
            errors.append(f"Missing required brand element: {required}")

    if errors:
        print("FAIL: Sisley Atlas Alizes validation failed:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"PASS: index.html ({size:,} bytes) passed all structural, typography, and brand checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
