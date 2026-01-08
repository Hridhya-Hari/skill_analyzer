import re

SKILLS = [
    "python", "java", "c", "c++", "javascript", "html", "css",
    "react", "node", "express", "flask", "django",
    "sql", "mysql", "mongodb",
    "machine learning", "data analysis", "nlp",
    "git", "github", "api"
]

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found_skills.append(skill)

    return list(set(found_skills))


