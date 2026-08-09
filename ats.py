import re


def check_contact(resume_text):
    score = 0
    passed = []
    suggestions = []

    email = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", resume_text)

    phone = re.search(r"\b\d{10}\b", resume_text)

    if email:
        score += 10
        passed.append("Email Found")
    else:
        suggestions.append("Add a professional email address.")

    if phone:
        score += 10
        passed.append("Phone Number Found")
    else:
        suggestions.append("Add a phone number.")

    return score, passed, suggestions


def check_sections(resume_text):
    score = 0
    passed = []
    suggestions = []

    sections = [
        "education",
        "skills",
        "projects",
        "experience",
        "certifications"
    ]

    for section in sections:

        if section in resume_text.lower():
            score += 10
            passed.append(section.capitalize())

        else:
            suggestions.append(f"Add a '{section.capitalize()}' section.")

    return score, passed, suggestions


def check_links(resume_text):

    score = 0
    passed = []
    suggestions = []

    if "github" in resume_text.lower():
        score += 10
        passed.append("GitHub")

    else:
        suggestions.append("Add your GitHub profile.")

    if "linkedin" in resume_text.lower():
        score += 10
        passed.append("LinkedIn")

    else:
        suggestions.append("Add your LinkedIn profile.")

    return score, passed, suggestions


def check_length(resume_text):

    score = 0
    passed = []
    suggestions = []

    words = len(resume_text.split())

    if words >= 250:
        score += 20
        passed.append("Good Resume Length")

    else:
        suggestions.append("Resume is too short.")

    return score, passed, suggestions


def calculate_ats(resume_text):

    total_score = 0

    passed_checks = []

    suggestions = []

    functions = [
        check_contact,
        check_sections,
        check_links,
        check_length
    ]

    for function in functions:

        score, passed, suggest = function(resume_text)

        total_score += score

        passed_checks.extend(passed)

        suggestions.extend(suggest)

    if total_score > 100:
        total_score = 100

    return total_score, passed_checks, suggestions