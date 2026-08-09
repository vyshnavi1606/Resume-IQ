from PyPDF2 import PdfReader
from skills import SKILLS
from ats import calculate_ats


def analyze(pdf_path, job_description):

    reader = PdfReader(pdf_path)

    resume_text = ""
    

    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            resume_text += extracted
    ats_score, ats_checks, ats_suggestions = calculate_ats(resume_text)

    required_skills = []

    for skill in SKILLS:
        if skill.lower() in job_description.lower():
            required_skills.append(skill)

    found = []
    missing = []

    for skill in required_skills:
        if skill.lower() in resume_text.lower():
            found.append(skill)
        else:
            missing.append(skill)

    if len(required_skills) == 0:
        match = 0
    else:
        match = (len(found) / len(required_skills)) * 100

    return (
    match,
    found,
    missing,
    ats_score,
    ats_checks,
    ats_suggestions
    )
    