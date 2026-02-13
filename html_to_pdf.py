#!/usr/bin/env python3
"""Convert HTML files in a folder to PDFs using Playwright (Chromium)."""

from __future__ import annotations

import argparse
import tempfile
import zipfile
from pathlib import Path
from typing import Iterable

from playwright.sync_api import sync_playwright


def iter_html_files(folder: Path) -> Iterable[Path]:
    """Recursively find all .html files in the folder."""
    return sorted(p for p in folder.rglob("*.html") if p.is_file())


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert all .html files in a folder or zip file to PDF using Playwright."
    )
    parser.add_argument(
        "--input",
        required=True,
        type=Path,
        help="Folder or .zip file containing .html files",
    )
    parser.add_argument(
        "--output",
        required=True,
        type=Path,
        help="Output folder for generated PDFs",
    )
    parser.add_argument(
        "--print-background",
        action="store_true",
        help="Include CSS backgrounds in the PDF",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_path: Path = args.input
    output_dir: Path = args.output

    if not input_path.exists():
        raise SystemExit(f"Input path not found: {input_path}")

    output_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp_dir:
        working_input_dir = input_path

        if input_path.is_file() and input_path.suffix.lower() == ".zip":
            print(f"Extracting {input_path}...")
            with zipfile.ZipFile(input_path, "r") as zip_ref:
                zip_ref.extractall(tmp_dir)
            working_input_dir = Path(tmp_dir)
        elif not input_path.is_dir():
            raise SystemExit(f"Input must be a folder or a .zip file: {input_path}")

        html_files = list(iter_html_files(working_input_dir))
        if not html_files:
            print(f"No .html files found in: {input_path}")
            return 0

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()

            for html_path in html_files:
                pdf_path = output_dir / f"{html_path.stem}.pdf"
                page.goto(html_path.resolve().as_uri())
                page.pdf(path=str(pdf_path), print_background=args.print_background)
                print(f"Wrote: {pdf_path}")

            browser.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
