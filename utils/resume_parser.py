import re


def extract_resume_info(text):

    info = {
        "name": "",
        "email": "",
        "phone": "",
        "github": "",
        "linkedin": ""
    }

    email = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    if email:
        info["email"] = email.group()

    phone = re.search(
        r'(\+91[- ]?)?[6-9]\d{9}',
        text
    )

    if phone:
        info["phone"] = phone.group()

    github = re.search(
        r'github\.com/[A-Za-z0-9_-]+',
        text,
        re.IGNORECASE
    )

    if github:
        info["github"] = github.group()

    linkedin = re.search(
        r'linkedin\.com/in/[A-Za-z0-9_-]+',
        text,
        re.IGNORECASE
    )

    if linkedin:
        info["linkedin"] = linkedin.group()

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    if lines:
        info["name"] = lines[0]

    return info