import pdfplumber
import pytesseract
from PIL import Image
import os

# 🔴 REQUIRED FOR WINDOWS
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_pdf(pdf_path):
    full_text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            # 1️⃣ Normal text
            text = page.extract_text()
            if text:
                full_text += f"\n--- Page {page_num} Text ---\n"
                full_text += text

            # 2️⃣ OCR from image
            image = page.to_image(resolution=300).original
            ocr_text = pytesseract.image_to_string(image)

            if ocr_text.strip():
                full_text += f"\n--- Page {page_num} OCR ---\n"
                full_text += ocr_text

    return full_text.strip()
