import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "java", "c++", "c#", ".net", "sql", "mysql", "postgresql",
    "excel", "power bi", "tableau", "machine learning", "deep learning",
    "artificial intelligence", "generative ai", "prompt engineering",
    "natural language processing", "nlp", "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "streamlit", "flask", "django", "react",
    "javascript", "html", "css", "rest api", "git", "github", "aws", "azure",
    "data analysis", "data visualization", "statistics", "etl", "mongodb",
    "asp.net core", "entity framework", "power query"
]

def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()

def extract_skills(text):
    text_norm = normalize(text)
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, text_norm):
            found.append(skill.upper() if skill in {"sql", "nlp", "html", "css", "aws", "api"} else skill.title())
    return sorted(set(found), key=str.lower)

def analyze_resume(resume_text, job_description):
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([resume_text, job_description])
    score = round(float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0]) * 100)
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(job_description))
    return {
        "score": score,
        "matched": sorted(resume_skills & jd_skills),
        "missing": sorted(jd_skills - resume_skills),
        "resume_skills": sorted(resume_skills),
        "jd_skills": sorted(jd_skills),
    }

def generate_suggestions(result, resume_text):
    suggestions = []
    if result["missing"]:
        suggestions.append("Review the missing skills and learn the ones that genuinely match your career goals.")
        suggestions.append("If you have experience with any missing skill, add a truthful example to your resume.")
    else:
        suggestions.append("Your resume includes the skills detected in this job description. Add measurable project or work examples.")
    if len(resume_text.split()) < 100:
        suggestions.append("Your resume text looks short. Consider adding relevant projects, responsibilities and achievements.")
    suggestions.append("Use clear bullet points and quantify achievements wherever possible.")
    suggestions.append("Tailor your professional summary to the role, without adding skills or experience you do not have.")
    return suggestions
