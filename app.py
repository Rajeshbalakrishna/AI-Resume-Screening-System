import streamlit as st
import pdfplumber
import pandas as pd

# Skill database
SKILLS_DB = [
    "python",
    "sql",
    "power bi",
    "tableau",
    "excel",
    "machine learning",
    "deep learning",
    "data science",
    "pandas",
    "numpy",
    "tensorflow",
    "pytorch",
    "nlp"
]

# Extract text from PDF
def extract_text(pdf_file):
    text = ""

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    return text.lower()

# Extract skills
def extract_skills(text):
    found_skills = []

    for skill in SKILLS_DB:
        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))

# Match score calculation
def calculate_match(jd_skills, resume_skills):

    matched = set(jd_skills).intersection(set(resume_skills))

    score = (len(matched) / len(jd_skills)) * 100 if jd_skills else 0

    return round(score, 2), list(matched)

# Streamlit UI
st.set_page_config(page_title="AI Resume Screening System")

st.title("📄 AI Resume Screening System")

st.write("Upload Resume PDF and Enter Job Description Skills")

# Job Description Skills
jd_input = st.text_area(
    "Enter Required Skills (comma separated)",
    "Python, SQL, Power BI, Machine Learning"
)

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    # Resume Text
    resume_text = extract_text(uploaded_file)

    # Resume Skills
    resume_skills = extract_skills(resume_text)

    # JD Skills
    jd_skills = [
        skill.strip().lower()
        for skill in jd_input.split(",")
    ]

    # Match Score
    score, matched_skills = calculate_match(
        jd_skills,
        resume_skills
    )

    missing_skills = list(
        set(jd_skills) - set(resume_skills)
    )

    st.success("Resume Processed Successfully")

    st.subheader("Match Score")
    st.metric("Resume Match %", f"{score}%")

    st.subheader("Skills Found in Resume")
    st.write(resume_skills)

    st.subheader("Matched Skills")
    st.write(matched_skills)

    st.subheader("Missing Skills")
    st.write(missing_skills)

    df = pd.DataFrame({
        "Matched Skills": matched_skills
    })

    st.subheader("Skill Report")
    st.dataframe(df)