# HTML to PDF (Playwright)

This script converts all `.html` files in a folder or a `.zip` file into PDFs using Playwright (Chromium).

## Prerequisites

- Python 3.9+ installed
- Internet access for the first-time Chromium download

## Step-by-step

### 1) Create a project folder

Put the script in its own folder, for example:

```
html-to-pdf/
  html_to_pdf.py
```

### 2) Create and activate a virtual environment

From inside the project folder:

```
python3 -m venv .venv
source .venv/bin/activate
```

You should now see `(.venv)` in your terminal prompt.

### 3) Install dependencies

```
pip install playwright
playwright install chromium
```

### 4) Run the script

```
python html_to_pdf.py --input "/path/to/html-files-or-zip" --output "/path/to/output-pdfs"
```

Example (Folder):

```
python html_to_pdf.py --input "/Users/diego.zito/Downloads/drive-download-20260213T143646Z-1-001" --output "./pdfs"
```

Example (Zip File):

```
python html_to_pdf.py --input "./example-run.zip" --output "./pdfs"
```

### Optional: include CSS backgrounds

```
python html_to_pdf.py --input "./example-run.zip" --output "./pdfs" --print-background
```

## Deactivate the virtual environment

When you are done:

```
deactivate
```

## Notes

- The script scans recursively (it will find HTML files in subfolders).
- Zip files are extracted to a temporary folder and cleaned up after processing.
- Output PDFs are named after the input HTML files.
