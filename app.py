# ================= 1. IMPORTS =================
import streamlit as st
import pdfplumber
import re

st.set_page_config(
    page_title="NLP Resume Analyzer",
    page_icon="📄",
    layout="wide"
)
# ================= SKILLS LIST =================
skills_list = [
    "Python",
    "SQL",
    "Machine Learning",
    "Data Analysis",
    "Excel",
    "Power BI",
    "Tableau",
    "Java",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "NLP",
    "Deep Learning",
    "Streamlit",
    "Pandas",
    "NumPy"
]

# ================= EDUCATION KEYWORDS =================
education_keywords = [
    "BACHELOR",
    "MASTER",
    "Bachelor",
    "Master",
    "B.E",
    "B.E.",
    "B.Tech",
    "M.Tech",
    "MBA",
    "University",
    "College",
    "SSC",
    "HSC"
]

# ================= EXPERIENCE KEYWORDS =================
experience_keywords = [
    "WORK EXPERIENCE",
    "Intern",
    "INTERN",
    "Experience",
    "EXPERIENCE",
    "Worked",
    "DATA ANALYST INTERN",
    "JUNIOR DATA ANALYST"
]

# ================= 2. FRONTEND =================
st.markdown("<h1 style='text-align: center;'>📄 NLP Resume Analyzer</h1>", unsafe_allow_html=True)

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload your resume PDF",
    type=["pdf"]
)


# ================= 3. EXTRACT TEXT =================
def extract_text(file):

    text = ""

    with pdfplumber.open(file) as pdf:

        for page in pdf.pages:

            if page.extract_text():

                text += page.extract_text()

    return text


# ================= 4. EXTRACT EMAIL =================
def extract_email(text):

    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if email:
        return email[0]

    return "Not Found"


# ================= 5. EXTRACT PHONE =================
def extract_phone(text):

    phone = re.findall(
        r"(\+?\d[\d\s\-\(\)]{8,20}\d)",
        text
    )

    if phone:
       return phone[0].replace(")", "").strip()

    return "Not Found"

# ================= 6. EXTRACT NAME =================
def extract_name(text):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line) > 0 and len(line.split()) <= 3:

            if "@" not in line and not any(char.isdigit() for char in line):

                return line

    return "Not Found"

# ================= EXTRACT SKILLS =================
def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in skills_list:

        if skill.lower() in text:

            found_skills.append(skill)

    return found_skills

# ================= EXTRACT EDUCATION =================
def extract_education(text):

    education_found = []

    lines = text.split("\n")

    for line in lines:

        for keyword in education_keywords:

            if keyword.lower() in line.lower():

                clean_line = line.strip()

                if (
    clean_line not in education_found
    and len(clean_line) > 10
    and "Certificate" not in clean_line
    and "/" not in clean_line
):

                    education_found.append(clean_line)

    return education_found

# ================= EXTRACT EXPERIENCE =================
def extract_experience(text):

    experience_found = []

    lines = text.split("\n")

    for line in lines:

        for keyword in experience_keywords:

            if keyword.lower() in line.lower():

                clean_line = line.strip()

                if (
                    clean_line not in experience_found
                    and len(clean_line) > 15
                    and "Certificate" not in clean_line
                    and "project" not in clean_line.lower()
                    and "University" not in clean_line
                    and "BACHELOR" not in clean_line
                    and "MASTER" not in clean_line
                    and "experience in" not in clean_line.lower()
                    and "skills" not in clean_line.lower()
                    and "analysis" not in clean_line.lower()
                    and "reports" not in clean_line.lower()
                    and len(clean_line.split()) < 20
                ):

                    experience_found.append(clean_line)

    return experience_found


# ================= RESUME SCORE =================
def calculate_resume_score(skills, education, experience, email, phone):

    score = 0

    # Skills Score
    if len(skills) >= 10:
        score += 30

    elif len(skills) >= 5:
        score += 20

    elif len(skills) >= 3:
        score += 10

    # Education Score
    if len(education) >= 2:
        score += 20

    elif len(education) == 1:
        score += 10

    # Experience Score
    if len(experience) >= 3:
        score += 30

    elif len(experience) >= 1:
        score += 20

    # Contact Information Score
    if email != "Not Found":
        score += 10

    if phone != "Not Found":
        score += 10

    return score

# ================= 6. MAIN LOGIC =================
if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    resume_text = extract_text(uploaded_file)

    # ===== FULL RESUME TEXT =====
    st.subheader("Extracted Resume Text")

    st.text(resume_text)

    # ===== EXTRACTION =====
    name = extract_name(resume_text)

    skills = extract_skills(resume_text)

    education = extract_education(resume_text)

    experience = extract_experience(resume_text)

    email = extract_email(resume_text)

    phone = extract_phone(resume_text)

    resume_score = calculate_resume_score(
    skills,
    education,
    experience,
    email,
    phone
)

    # ===== EXTRACTED DETAILS =====
    st.subheader("Extracted Details")
    st.metric("Resume Score", f"{resume_score}/100")

    col1, col2 = st.columns(2)

    # LEFT COLUMN
    with col1:

        st.subheader(" Contact Information")

        st.write("Name:", name)

        st.write("Email:", email)

        st.write("Phone Number:", phone)

    # RIGHT COLUMN
    with col2:

        st.subheader(" Skills")

        for skill in skills:
            st.write("•", skill)

        st.subheader("Education")

        for edu in education:
            st.write("•", edu)

        st.subheader(" Experience")

        for exp in experience:
            st.write("•", exp)