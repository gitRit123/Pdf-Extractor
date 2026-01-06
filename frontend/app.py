import streamlit as st
import requests

st.title("📄 PDF Text & Image Extractor")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    files = {"file": uploaded_file}
    response = requests.post(
        "http://127.0.0.1:8000/extract",
        files=files
    )

    if response.status_code == 200:
        st.text_area(
            "Extracted Text",
            response.json()["extracted_text"],
            height=400
        )
    else:
        st.error("Failed to extract text")
