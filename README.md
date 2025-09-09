# Social Media Content Analyzer

Analyzes uploaded PDFs or images, extracts text, and suggests improvements for social media engagement.

## Features
- Drag & drop PDF and image upload
- PDF parsing with pdfplumber
- OCR on images (pytesseract + OCR.Space fallback)
- Engagement suggestions based on text heuristics

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run src/app.py
```

## Docker
```bash
docker build -t smca .
docker run -p 8501:8501 smca
```

## Deployment
- Use Streamlit Cloud (requires OCR.Space API key) or Docker hosting (Render, DO, etc.).
