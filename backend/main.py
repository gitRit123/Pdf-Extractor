from fastapi import FastAPI, UploadFile, File
from extractor import extract_text_from_pdf
import shutil
import os

app = FastAPI()

@app.post("/extract")
async def extract_pdf(file: UploadFile = File(...)):
    temp_path = f"temp_{file.filename}"

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text_from_pdf(temp_path)
    os.remove(temp_path)

    return {"extracted_text": extracted_text}
