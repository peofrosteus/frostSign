import sys
import os
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from io import BytesIO

# Usage: python sign_pdf.py input.pdf signer1_name signer1_personnummer signer1_timestamp [signer2_name signer2_personnummer signer2_timestamp ...]

def create_info_page(signers):
    packet = BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    # Header (A4 height is 842 points)
    can.setFont("Helvetica-Bold", 18)
    can.drawString(50, 800, "Signed via frostSign")
    # Sub-header
    can.setFont("Helvetica", 14)
    can.drawString(50, 770, "Digital Signatures")
    y = 740
    for idx, signer in enumerate(signers, 1):
        name, personnummer, timestamp = signer
        can.drawString(50, y, f"Signer {idx}: {name} (Personnummer: {personnummer}) at {timestamp}")
        y -= 30
    can.save()
    packet.seek(0)
    return packet


# --- USER INPUT SECTION ---
input_pdf = "Uppdragsavtal_CarolineTiveus.pdf"  # Filename in unsignedDocuments
signers = [
    ("Cecilia Frosteus", "860215-0727", "2025-10-10 17:23"),
    ("Caroline Tiveus", "790724-0068", "2025-10-12 16:02"),
]
# --------------------------

input_path = os.path.join("unsignedDocuments", input_pdf)
output_pdf = os.path.splitext(input_pdf)[0] + "-signed.pdf"
output_path = os.path.join("signedDocuments", output_pdf)

# Read original PDF
reader = PdfReader(input_path)
writer = PdfWriter()
for page in reader.pages:
    writer.add_page(page)

# Create info page
info_page_stream = create_info_page(signers)
info_reader = PdfReader(info_page_stream)
writer.add_page(info_reader.pages[0])

# Write output
with open(output_path, "wb") as f:
    writer.write(f)
print(f"Signed PDF saved to {output_path}")
