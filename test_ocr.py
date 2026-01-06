import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR"

img = Image.open("sample.png")
print(pytesseract.image_to_string(img))
