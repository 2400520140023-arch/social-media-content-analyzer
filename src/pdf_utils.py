import pdfplumber
import io

def extract_text_from_pdf_bytes(pdf_bytes: bytes) -> str:
    full_text = []
    try:
        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    full_text.append(text)
    except Exception as e:
        raise RuntimeError(f"PDF parsing failed: {e}")
    return "\n\n".join(full_text)
