from flask import Flask, render_template, request
import pdfplumber
import re
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["resume"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    text = ""

    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    # Name Extraction
    lines = text.split("\n")

    name = "Not Found"

    for line in lines:
        line = line.strip()

        if len(line) > 2 and len(line.split()) <= 4:
            if not re.search(r'@|\d', line):
                name = line
                break

    # Email Extraction
    email = re.findall(r'[\w\.-]+@[\w\.-]+', text)

    # Phone Extraction
    phone = re.findall(r'\b\d{10}\b', text)

    # Skills Extraction
    skills_list = [
        "Python",
        "Java",
        "C++",
        "SQL",
        "Machine Learning",
        "Flask",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "NodeJS",
        "Data Analysis",
        "Pandas",
        "NumPy"
    ]

    found_skills = []

    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return render_template(
        "index.html",
        name=name,
        email=email,
        phone=phone,
        skills=found_skills
    )

if __name__ == "__main__":
    app.run(debug=True)