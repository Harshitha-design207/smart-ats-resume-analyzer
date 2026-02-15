from flask import Flask, render_template, request
from docx import Document
import PyPDF2

app = Flask(__name__)

# ==============================
# MULTI-DOMAIN JOB ROLES
# ==============================

job_roles = {

    # IT Roles
    "Data Scientist": ["python", "machine learning", "sql", "pandas", "statistics", "data analysis"],
    "Software Developer": ["python", "java", "c++", "algorithms", "problem solving"],
    "Web Developer": ["html", "css", "javascript", "react", "flask"],
    "Cyber Security Analyst": ["networking", "security", "linux", "penetration testing"],
    "Cloud Engineer": ["aws", "azure", "cloud", "docker", "devops"],

    # Non-IT Roles
    "HR Executive": ["communication", "recruitment", "management", "interviewing"],
    "Marketing Executive": ["marketing", "sales", "strategy", "communication"],
    "Accountant": ["accounting", "finance", "tally", "excel"],
    "Business Analyst": ["analysis", "excel", "reporting", "communication"],

    # Teaching Roles
    "School Teacher": ["teaching", "lesson planning", "classroom management", "communication"],
    "Lecturer": ["subject knowledge", "research", "presentation", "teaching"],
    "Assistant Professor": ["research", "publications", "mentoring", "teaching"],

    # Students / Freshers
    "Graduate Trainee": ["basic programming", "communication", "teamwork"],
    "Internship Role": ["learning", "adaptability", "problem solving"],
    "Entry-Level Analyst": ["excel", "data analysis", "reporting"]
}

# ==============================
# GRADE CALCULATION
# ==============================

def calculate_grade(match):
    if match >= 80:
        return "A"
    elif match >= 60:
        return "B"
    elif match >= 40:
        return "C"
    else:
        return "D"

# ==============================
# FILE TEXT EXTRACTION FUNCTION
# ==============================

def extract_text(file):
    filename = file.filename.lower()

    try:
        # TXT File
        if filename.endswith(".txt"):
            return file.read().decode("utf-8", errors="ignore").lower()

        # Word File
        elif filename.endswith(".docx"):
            doc = Document(file)
            text = ""
            for para in doc.paragraphs:
                text += para.text + " "
            return text.lower()

        # PDF File
        elif filename.endswith(".pdf"):
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + " "
            return text.lower()

        else:
            return ""

    except:
        return ""

# ==============================
# ROUTES
# ==============================

@app.route("/")
def home():
    return render_template("index.html", roles=job_roles.keys())

@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["resume_file"]
    selected_role = request.form["role"]

    resume_text = extract_text(file)

    required_skills = job_roles[selected_role]
    matched_skills = []

    for skill in required_skills:
        if skill in resume_text:
            matched_skills.append(skill)

    match_percentage = int((len(matched_skills) / len(required_skills)) * 100)
    missing_skills = list(set(required_skills) - set(matched_skills))
    grade = calculate_grade(match_percentage)

    return render_template(
        "result.html",
        role=selected_role,
        match=match_percentage,
        matched=matched_skills,
        missing=missing_skills,
        grade=grade
    )

# ==============================
# RUN APP
# ==============================

if __name__ == "__main__":
    app.run(debug=True)