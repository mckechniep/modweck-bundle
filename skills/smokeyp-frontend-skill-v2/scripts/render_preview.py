#!/usr/bin/env python3
"""render_preview.py — screenshot a studio-frontend scaffold across breakpoints.

Usage:
    python3 scripts/render_preview.py <path-to-html> [--out <dir>] [--name <prefix>]

Produces:
    <out>/<prefix>-320.png
    <out>/<prefix>-768.png
    <out>/<prefix>-1024.png
    <out>/<prefix>-1440.png

The script is deliberately small. It exists so the skill's "run the dev server
and inspect the page" step is actually executable rather than aspirational.

Requires Playwright. On WSL2, after `pip install playwright`, run
`playwright install --with-deps chromium` once. The script detects missing
browsers and prints actionable guidance rather than crashing.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

BREAKPOINTS = [
    ("320",  320,  640),
    ("768",  768,  1024),
    ("1024", 1024, 768),
    ("1440", 1440, 900),
]


def resolve_url(path: Path) -> str:
    if not path.exists():
        raise SystemExit(f"HTML file not found: {path}")
    return path.resolve().as_uri()


def render(
    html_path: Path,
    out_dir: Path,
    name: str,
    full_page: bool = True,
) -> int:
    try:
        from playwright.sync_api import Error as PWError, sync_playwright
    except ImportError:
        print(
            "Playwright is not installed.\n"
            "  pip install playwright\n"
            "  playwright install --with-deps chromium",
            file=sys.stderr,
        )
        return 2

    out_dir.mkdir(parents=True, exist_ok=True)
    url = resolve_url(html_path)

    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(headless=True)
        except PWError as exc:
            print(
                "Chromium failed to launch. On WSL2, run:\n"
                "  playwright install --with-deps chromium\n"
                f"Underlying error: {exc}",
                file=sys.stderr,
            )
            return 3

        for label, width, height in BREAKPOINTS:
            context = browser.new_context(
                viewport={"width": width, "height": height},
                device_scale_factor=2,
                reduced_motion="reduce",
            )
            page = context.new_page()
            try:
                page.goto(url, wait_until="networkidle", timeout=15000)
            except PWError as exc:
                print(f"[{label}] failed to load {url}: {exc}", file=sys.stderr)
                context.close()
                continue
            target = out_dir / f"{name}-{label}.png"
            page.screenshot(path=str(target), full_page=full_page)
            print(f"wrote {target}")
            context.close()

        browser.close()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path, help="Path to HTML file to render")
    parser.add_argument("--out", type=Path, default=Path("output/screens"),
                        help="Directory for screenshots (default: output/screens)")
    parser.add_argument("--name", default=None,
                        help="Filename prefix (default: derived from HTML stem)")
    parser.add_argument("--viewport-only", action="store_true",
                        help="Capture viewport only, not full page")
    args = parser.parse_args()

    name = args.name or args.html.stem
    return render(args.html, args.out, name, full_page=not args.viewport_only)


if __name__ == "__main__":
    raise SystemExit(main())
