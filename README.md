# AI-Powered Resume Analyzer

A beginner-friendly resume analysis application built with Python, Streamlit, PDFPlumber and scikit-learn.

## Features
- Upload a text-based resume in PDF format.
- Paste a job description.
- Extract commonly used technical skills from both texts.
- Show matching skills and skills mentioned in the JD but not detected in the resume.
- Calculate a TF-IDF cosine similarity score.
- Provide basic resume improvement suggestions.

## Tech stack
- Python
- Streamlit
- PDFPlumber
- scikit-learn (TF-IDF and cosine similarity)

## Run locally

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment (recommended).

### Windows
```bash
python -m venv venv
venv\\Scripts\\activate
```

### macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

5. Install dependencies:
```bash
pip install -r requirements.txt
```

6. Start the application:
```bash
streamlit run app.py
```

The app will open in your browser, usually at `http://localhost:8501`.

## How it works
1. PDFPlumber extracts readable text from the uploaded PDF.
2. A simple skill dictionary identifies selected technical skills in the resume and job description.
3. TF-IDF converts both texts into numerical vectors.
4. Cosine similarity calculates a text similarity score.
5. The app displays matching skills, missing detected skills and suggestions.

## Important limitations
- The score is a text similarity estimate, not a hiring probability or ATS score.
- The skill detector uses a predefined list. It may miss synonyms, context and skills not included in that list.
- Scanned/image-only PDFs may not work because OCR is not included.
- Resume content is processed by the running app; do not upload sensitive personal documents to public deployments unless you understand the hosting provider's privacy and data-retention policies.
- Suggestions are rule-based. This version does not call an external Generative AI API.

## Possible future improvements
- Add OCR for scanned resumes.
- Add an optional LLM integration for more detailed feedback.
- Support DOCX files.
- Add role-specific skill dictionaries and downloadable reports.

## Interview explanation
"I built a Resume Analyzer using Python and Streamlit. It accepts a resume PDF and a job description. I use PDFPlumber to extract the resume text, a skill-matching function to identify technical skills, and TF-IDF with cosine similarity to estimate how closely the two texts match. It then displays matching skills, skills mentioned in the job description but not detected in the resume, and improvement suggestions."

## License
MIT
