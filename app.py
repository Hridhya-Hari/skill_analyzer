from flask import Flask, request, jsonify
from flask_cors import CORS
import PyPDF2
from skill_extractor import extract_skills

app = Flask(__name__)
CORS(app)
@app.route("/")
def home():
    return "Backend is running successfully"


ROLE_SKILLS = {
    "frontend": ["html", "css", "javascript", "react"],
    "backend": ["python", "flask", "node", "sql", "api"],
    "data": ["python", "machine learning", "data analysis", "nlp"]
}

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    return text

@app.route("/analyze", methods=["POST"])
def analyze_resume():
    file = request.files["resume"]
    role = request.form["role"]

    text = extract_text_from_pdf(file)
    extracted_skills = extract_skills(text)

    required_skills = ROLE_SKILLS.get(role, [])
    matched = list(set(extracted_skills) & set(required_skills))
    missing = list(set(required_skills) - set(matched))

    match_percentage = int((len(matched) / len(required_skills)) * 100) if required_skills else 0

    return jsonify({
        "extracted_skills": extracted_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "match_percentage": match_percentage
    })

if __name__ == "__main__":
    app.run(debug=True)