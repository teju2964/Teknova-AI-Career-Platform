
import os
import re
import uuid
from pathlib import Path

import fitz
from docx import Document
from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Application configuration
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"

UPLOAD_FOLDER.mkdir(exist_ok=True)

app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {"pdf", "docx"}

# Skill database for initial skill extraction
SKILL_DATABASE = {
    "Python": ["python"],
    "Java": ["java"],
    "SQL": ["sql", "mysql", "postgresql"],
    "Machine Learning": ["machine learning", "scikit-learn"],
    "Deep Learning": ["deep learning", "tensorflow", "pytorch"],
    "Data Analysis": ["data analysis", "pandas", "numpy"],
    "Data Engineering": ["data engineering", "pyspark", "etl"],
    "Artificial Intelligence": ["artificial intelligence", " ai "],
    "Generative AI": ["generative ai", "gen ai", "llm"],
    "NLP": ["natural language processing", "nlp"],
    "Flask": ["flask"],
    "Django": ["django"],
    "Docker": ["docker"],
    "Git": ["git", "github"],
    "AWS": ["aws", "amazon web services"],
    "Cybersecurity": ["cybersecurity", "cyber security"],
    "Network Security": ["network security"],
    "SIEM": ["siem", "splunk", "sentinel"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "HTML": ["html"],
    "CSS": ["css"],
    "JavaScript": ["javascript"],
    "React": ["react"],
    "REST API": ["rest api", "restful api"],
    "Linux": ["linux"],
    "GitHub Actions": ["github actions", "ci/cd"]
}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def extract_pdf_text(file_path):
    text = ""

    with fitz.open(file_path) as document:
        for page in document:
            text += page.get_text() + "\n"

    return text.strip()


def extract_docx_text(file_path):
    document = Document(file_path)

    paragraphs = [
        paragraph.text for paragraph in document.paragraphs
    ]

    return "\n".join(paragraphs).strip()


def extract_resume_text(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    if extension == ".docx":
        return extract_docx_text(file_path)

    return ""


def extract_skills(text):
    text_lower = " " + text.lower() + " "
    found_skills = []

    for skill, keywords in SKILL_DATABASE.items():
        for keyword in keywords:
            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, text_lower):
                found_skills.append(skill)
                break

    return sorted(found_skills)


def calculate_match(resume_skills, job_skills):
    if not job_skills:
        return 0

    matched = set(resume_skills) & set(job_skills)

    return round((len(matched) / len(set(job_skills))) * 100, 2)


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to TekNova AI Career Platform",
        "status": "running",
        "version": "1.0.0"
    })


# Health check
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "application": "TekNova AI Resume Analyzer"
    })


# Resume upload and extraction
@app.route("/api/upload-resume", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return jsonify({
            "error": "Please attach a resume using the 'resume' field."
        }), 400

    file = request.files["resume"]

    if not file.filename:
        return jsonify({"error": "No file selected."}), 400

    if not allowed_file(file.filename):
        return jsonify({
            "error": "Only PDF and DOCX files are supported."
        }), 400

    original_name = secure_filename(file.filename)

    if not original_name:
        return jsonify({"error": "Invalid filename."}), 400

    extension = Path(original_name).suffix.lower()
    unique_name = f"{uuid.uuid4().hex}{extension}"

    file_path = UPLOAD_FOLDER / unique_name

    try:
        file.save(file_path)

        resume_text = extract_resume_text(str(file_path))

        if not resume_text:
            return jsonify({
                "error": "No readable text found. Scanned PDFs require OCR."
            }), 422

        skills = extract_skills(resume_text)

        return jsonify({
            "message": "Resume uploaded successfully.",
            "filename": original_name,
            "extracted_text": resume_text,
            "skills": skills,
            "skill_count": len(skills)
        }), 200

    except Exception:
        app.logger.exception("Resume processing failed")

        return jsonify({
            "error": "Unable to process resume. Check the file format."
        }), 500

    finally:
        if file_path.exists():
            file_path.unlink()


# Extract skills from text
@app.route("/api/extract-skills", methods=["POST"])
def skill_analysis():

    data = request.get_json(silent=True) or {}
    resume_text = data.get("text", "")

    if not isinstance(resume_text, str) or not resume_text.strip():
        return jsonify({"error": "Resume text is required."}), 400

    skills = extract_skills(resume_text)

    return jsonify({
        "skills": skills,
        "total_skills": len(skills)
    })


# Job matching and gap analysis
@app.route("/api/match-jobs", methods=["POST"])
def match_jobs():

    data = request.get_json(silent=True) or {}

    resume_skills = data.get("resume_skills", [])
    jobs = data.get("jobs", [])

    if not isinstance(resume_skills, list):
        return jsonify({"error": "resume_skills must be a list."}), 400

    if not isinstance(jobs, list):
        return jsonify({"error": "jobs must be a list."}), 400

    if not all(isinstance(skill, str) for skill in resume_skills):
        return jsonify({"error": "Skills must be text values."}), 400

    results = []

    for job in jobs:

        if not isinstance(job, dict):
            continue

        title = job.get("title", "Untitled Role")
        required_skills = job.get("required_skills", [])

        if not isinstance(required_skills, list):
            continue

        if not all(isinstance(skill, str) for skill in required_skills):
            continue

        matched = sorted(
            set(resume_skills) & set(required_skills)
        )

        missing = sorted(
            set(required_skills) - set(resume_skills)
        )

        score = calculate_match(resume_skills, required_skills)

        results.append({
            "job_title": title,
            "match_percentage": score,
            "matched_skills": matched,
            "missing_skills": missing
        })

    results.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return jsonify({
        "message": "Job matching completed.",
        "recommendations": results
    })


# Complete resume gap analysis
@app.route("/api/analyze", methods=["POST"])
def analyze_resume():

    data = request.get_json(silent=True) or {}

    resume_text = data.get("resume_text", "")
    job_description = data.get("job_description", "")

    if not isinstance(resume_text, str) or not isinstance(job_description, str):
        return jsonify({"error": "Inputs must be text."}), 400

    if not resume_text.strip() or not job_description.strip():
        return jsonify({
            "error": "Resume text and job description are required."
        }), 400

    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    matched_skills = sorted(
        set(resume_skills) & set(required_skills)
    )

    missing_skills = sorted(
        set(required_skills) - set(resume_skills)
    )

    match_percentage = calculate_match(
        resume_skills,
        required_skills
    )

    return jsonify({
        "match_percentage": match_percentage,
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommendation": (
            "Good match" if match_percentage >= 70
            else "Needs improvement"
        )
    })


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "error": "File size exceeds the 5 MB limit."
    }), 413


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )
