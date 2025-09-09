import streamlit as st
import io, os, pdfplumber, requests
from dotenv import load_dotenv
from pdf_utils import extract_text_from_pdf_bytes
from ocr_utils import robust_ocr

load_dotenv()

st.set_page_config(page_title="Social Media Content Analyzer", layout="wide")
st.title("Social Media Content Analyzer")
st.write("Upload PDFs or images. The app extracts text and suggests engagement improvements.")

with st.sidebar:
    st.header("Upload")
    uploaded = st.file_uploader("Drag & drop files or browse", type=["pdf","png","jpg","jpeg"], accept_multiple_files=True)

if not uploaded:
    st.info("Upload PDFs or images to analyze.")
    st.stop()

for f in uploaded:
    st.markdown(f"### File: `{f.name}`")
    if f.type.startswith("image/"):
        st.image(f, caption=f.name)
    with st.spinner(f"Processing {f.name} ..."):
        raw = f.read()
        extracted = ""
        if f.type == "application/pdf":
            try:
                extracted = extract_text_from_pdf_bytes(raw)
            except Exception as e:
                st.error(f"PDF parsing error: {e}")
        else:
            try:
                extracted = robust_ocr(raw)
            except Exception as e:
                st.error(f"OCR error: {e}")
        if not extracted:
            st.warning("No text extracted.")
        else:
            st.text_area("Extracted text", extracted[:10000], height=300)
            st.subheader("Engagement Suggestions")
            suggestions = []
            if len(extracted.split()) < 50:
                suggestions.append("Post is short — add more context.")
            if "!" in extracted:
                suggestions.append("Exclamation marks can boost engagement if used sparingly.")
            if "#" not in extracted:
                suggestions.append("Add 2-3 relevant hashtags for discoverability.")
            if "http" in extracted:
                suggestions.append("Links found — ensure a clear CTA near the link.")
            if not suggestions:
                suggestions.append("Text looks good. Consider A/B testing headlines.")
            for s in suggestions:
                st.markdown(f"- {s}")
