import pdfplumber
import os
import re


SECTION_HEADERS = {
    "skills": ["skills", "technical skills", "core competencies"],
    "projects": ["projects", "academic projects"],
    "experience": ["experience", "internship", "work experience"],
    "leadership": ["leadership", "positions of responsibility", "responsibility"],
    "certifications": ["certifications", "courses", "licenses"]
}


def extract_text_from_pdf(pdf_path):
    full_text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"

    return full_text.strip()


def extract_resume_sections(text):
    lower_text = text.lower()

    section_presence = {
        "skills": 0,
        "projects": 0,
        "experience": 0,
        "leadership": 0,
        "certifications": 0
    }

    for section, keywords in SECTION_HEADERS.items():
        for keyword in keywords:
            if keyword in lower_text:
                section_presence[section] = 1
                break

    # count bullet/project-like lines
    project_count = len(re.findall(r"project", lower_text))
    internship_count = len(re.findall(r"intern", lower_text))

    return {
        **section_presence,
        "project_count": project_count,
        "internship_count": internship_count
    }


def load_all_resumes(folder_path="backend/data/resumes"):
    resumes = []

    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            path = os.path.join(folder_path, file)
            text = extract_text_from_pdf(path)
            sections = extract_resume_sections(text)

            resumes.append({
                "filename": file,
                "text": text,
                "sections": sections,
                "path": path
            })

    return resumes