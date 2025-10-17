# frostSign

A simple Python tool to digitally sign PDF documents by appending a page with signer information.

## Features
- Appends a summary page to the end of a PDF with:
  - Signer name
  - Swedish personnummer
  - Timestamp of signing
  - Custom header: "Signed via frostSign"
- Keeps original document pages unchanged
- Easy to configure signer info in the script

## Requirements
- Python 3.7+
- Packages: `PyPDF2`, `reportlab`

Install dependencies (system-wide):
```bash
pip3 install --user PyPDF2 reportlab
```

Or use the provided virtual environment (recommended):
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install PyPDF2 reportlab
```

## Usage
1. Place the PDF to be signed in the `unsignedDocuments/` folder.
2. Edit `sign_pdf.py` to set:
   - `input_pdf` (filename in `unsignedDocuments/`)
   - `signers` (list of tuples: name, personnummer, timestamp)
3. Run the script:
   - With system Python:
     ```bash
     python3 sign_pdf.py
     ```
   - Or with the virtual environment:
     ```bash
     .venv/bin/python sign_pdf.py
     ```
4. The signed PDF will be saved in `signedDocuments/` with the suffix `-signed.pdf`.

## Example
```python
input_pdf = "example.pdf"
signers = [
    ("Anna Svensson", "850101-1234", "2025-10-17 14:23"),
    ("Erik Johansson", "900202-5678", "2025-10-17 15:10"),
]
```

## License
MIT
