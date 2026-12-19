import re
import pdfplumber
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils import extract_skills, analyze_resume, generate_suggestions

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI-Powered Resume Analyzer")
st.caption("Compare a resume with a job description and identify matching and missing skills.")

with st.sidebar:
    st.header("About this project")
    st.write("A beginner-friendly NLP project using Python, Streamlit and TF-IDF similarity.")
    st.info("The match score is an automated text-similarity estimate, not a hiring decision.")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste the Job Description", height=220,
    placeholder="Paste the role responsibilities and required skills here...")

if st.button("Analyze Resume", type="primary", use_container_width=True):
    if not uploaded_file or not job_description.strip():
        st.warning("Please upload a PDF resume and enter a job description.")
    else:
        try:
            with pdfplumber.open(uploaded_file) as pdf:
                resume_text = "\n".join(page.extract_text() or "" for page in pdf.pages)
            if not resume_text.strip():
                st.error("No readable text found. Please upload a text-based PDF, not a scanned image.")
            else:
                result = analyze_resume(resume_text, job_description)
                st.subheader("Analysis Results")
                c1, c2, c3 = st.columns(3)
                c1.metric("Resume–JD similarity", f"{result['score']}%")
                c2.metric("Matching skills", len(result["matched"]))
                c3.metric("Skills to develop", len(result["missing"]))

                left, right = st.columns(2)
                with left:
                    st.markdown("#### ✅ Matching skills")
                    if result["matched"]:
                        st.write(", ".join(result["matched"]))
                    else:
                        st.write("No matching skills from the supported skill list were detected.")
                with right:
                    st.markdown("#### 🎯 Skills mentioned in JD but not detected in resume")
                    if result["missing"]:
                        st.write(", ".join(result["missing"]))
                    else:
                        st.write("No missing skills detected from the supported skill list.")

                st.markdown("#### 💡 Suggestions")
                for suggestion in generate_suggestions(result, resume_text):
                    st.write(f"• {suggestion}")

                with st.expander("View extracted resume text"):
                    st.text(resume_text[:12000])
                with st.expander("How is the score calculated?"):
                    st.write("The app converts the resume and job description into TF-IDF vectors and calculates cosine similarity. It is a basic text similarity score, not a probability of getting selected.")
        except Exception as exc:
            st.error(f"Could not analyze this file: {exc}")

st.divider()
st.caption("Built with Python • Streamlit • PDFPlumber • scikit-learn")
