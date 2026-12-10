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

    # 8. UI/UX structural invariants (modal input coverage, z-index ladder, line-clamp, reduced motion)
    if style_match:
        css = style_match.group(1)

        for selector in (".modal input", ".modal select", ".modal textarea"):
            if selector not in css:
                errors.append(f"Missing unified modal control CSS selector: {selector}")

        map_wrap_m = re.search(r"\.map-wrap\s*\{([^}]*)\}", css)
        if not map_wrap_m or "isolation: isolate" not in map_wrap_m.group(1):
            errors.append(".map-wrap must declare `isolation: isolate` to contain Leaflet panes")

        def extract_z(selector_re: str, label: str) -> int | None:
            m = re.search(selector_re + r"\s*\{[^}]*z-index\s*:\s*(\d+)", css)
            if not m:
                errors.append(f"Missing explicit z-index for {label}")
                return None
            return int(m.group(1))

        z_map = extract_z(r"\.map-wrap", ".map-wrap")
        z_dock = extract_z(r"\.sticky-filter-dock", ".sticky-filter-dock")
        z_modal = extract_z(r"\.modal-backdrop", ".modal-backdrop")
        z_lightbox = extract_z(r"\.contact-lightbox-backdrop", ".contact-lightbox-backdrop")
        z_tooltip = extract_z(r"\.app-tooltip", ".app-tooltip")
        z_peek = extract_z(r"\.contact-photo-peek", ".contact-photo-peek")
        if all(v is not None for v in (z_map, z_dock, z_modal, z_lightbox, z_tooltip, z_peek)):
            if not (z_map < z_dock < z_modal < z_lightbox < z_tooltip <= z_peek):
                errors.append(
                    f"Broken z-index ladder: map={z_map}, dock={z_dock}, modal={z_modal}, "
                    f"lightbox={z_lightbox}, tooltip={z_tooltip}, peek={z_peek}"
                )

        if "-webkit-line-clamp: 2" not in css or "-webkit-line-clamp: unset" not in css:
            errors.append("Missing 2-line title clamp (-webkit-line-clamp: 2) or detail-modal unclamped override")

        if "prefers-reduced-motion" not in css:
            errors.append("Missing prefers-reduced-motion media query for arrival animations")

    if errors:
        print("FAIL: Sisley Atlas Alizes validation failed:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"PASS: index.html ({size:,} bytes) passed all structural, typography, UI invariant, and brand checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
