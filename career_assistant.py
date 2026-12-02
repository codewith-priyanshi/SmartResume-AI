
import re


QUESTION_BANK = {
    "Python": [
        "What are the main features of Python?",
        "What is the difference between a list and a tuple?",
        "What are functions and modules in Python?"
    ],
    "Machine Learning": [
        "What is Machine Learning?",
        "Explain supervised and unsupervised learning.",
        "What is overfitting, and how can you prevent it?"
    ],
    "Artificial Intelligence": [
        "What is Artificial Intelligence?",
        "What is the difference between AI and Machine Learning?"
    ],
    "Data Analysis": [
        "What are the main steps involved in data analysis?",
        "How do you handle missing values in a dataset?"
    ],
    "NumPy": [
        "What is NumPy, and why is it used?",
        "What is the difference between a Python list and a NumPy array?"
    ],
    "Pandas": [
        "What is Pandas?",
        "What is the difference between a Series and a DataFrame?"
    ],
    "Scikit-learn": [
        "What is Scikit-learn?",
        "How do you split a dataset into training and testing sets?"
    ],
    "SQL": [
        "What is the difference between WHERE and HAVING?",
        "Explain primary key and foreign key.",
        "What are different types of SQL joins?"
    ],
    "MySQL": [
        "What is MySQL?",
        "What is the difference between DELETE, DROP and TRUNCATE?"
    ],
    "HTML": [
        "What is HTML?",
        "What is the difference between block and inline elements?"
    ],
    "CSS": [
        "What is the CSS box model?",
        "What is the difference between Flexbox and Grid?"
    ],
    "JavaScript": [
        "What is JavaScript?",
        "What is the difference between let, const and var?"
    ],
    "React": [
        "What is React.js?",
        "What are components and props in React?"
    ],
    "Git": [
        "What is Git, and why is it used?",
        "What is the difference between Git and GitHub?"
    ],
    "GitHub": [
        "How do you upload a project to GitHub?",
        "What is a pull request?"
    ],
    "Deep Learning": [
        "What is Deep Learning?",
        "What is the difference between ANN and CNN?"
    ],
    "NLP": [
        "What is Natural Language Processing?",
        "What is tokenization in NLP?"
    ],
    "FastAPI": [
        "What is FastAPI?",
        "What is an API endpoint?"
    ],
    "Flask": [
        "What is Flask?",
        "What is routing in Flask?"
    ],
    "Data Structures": [
        "What are the main types of data structures?",
        "What is the difference between a stack and a queue?"
    ],
    "OOP": [
        "What are the four pillars of OOP?",
        "Explain inheritance and polymorphism."
    ]
}


def generate_interview_questions(job_description):

    questions = []
    detected_skills = []

    jd_lower = job_description.lower()

    for skill, skill_questions in QUESTION_BANK.items():

        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, jd_lower):
            detected_skills.append(skill)
            questions.extend(skill_questions[:2])

    # General role-related questions
    role_questions = [
        "Tell me about yourself.",
        "Why are you interested in this internship?",
        "Explain one technical project you have worked on.",
        "What are your strengths and weaknesses?",
        "How do you approach solving a technical problem?"
    ]

    # Remove duplicate questions and limit technical questions
    questions = list(dict.fromkeys(questions))[:10]

    return {
        "technical": questions,
        "hr": role_questions,
        "skills": detected_skills
    }


def generate_resume_suggestions(resume_text, job_description):

    suggestions = []

    resume_lower = resume_text.lower()
    jd_lower = job_description.lower()

    # Detect job-related skills
    matched_skills = []
    missing_skills = []

    for skill in QUESTION_BANK.keys():

        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, jd_lower):

            if re.search(pattern, resume_lower):
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

    # Skill suggestions
    if missing_skills:
        suggestions.append(
            "Add relevant skills if you genuinely know them: "
            + ", ".join(missing_skills)
        )

    # Resume section checks
    sections = {
        "Education": ["education", "qualification"],
        "Projects": ["projects", "project"],
        "Experience": ["experience", "internship"],
        "Technical Skills": ["skills", "technical skills"]
    }

    for section, keywords in sections.items():

        if not any(word in resume_lower for word in keywords):

            suggestions.append(
                f"Add a clear {section} section to your resume."
            )

    # Check contact information
    if not re.search(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b", resume_text):
        suggestions.append(
            "Add a valid email address in your contact information."
        )

    if not re.search(r"\b\d{10}\b", resume_text):
        suggestions.append(
            "Add your contact number in your resume."
        )

    # Check project details
    if "project" in resume_lower and len(resume_text.split()) < 200:
        suggestions.append(
            "Explain your projects in more detail, including technologies "
            "used, your contribution and outcomes."
        )

    if not suggestions:
        suggestions.append(
            "Your resume covers the basic checks. Improve it further "
            "by adding measurable project outcomes and achievements."
        )

    return {
        "suggestions": suggestions,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
