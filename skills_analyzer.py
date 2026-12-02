
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILLS = [
    "Python",
    "Java",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Node.js",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Analysis",
    "NumPy",
    "Pandas",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "NLP",
    "Git",
    "GitHub",
    "Communication Skills",
    "Problem Solving",
    "Data Structures",
    "OOP",
    "FastAPI",
    "Flask",
    "MySQL",
    "MongoDB",
    "Power BI",
    "Excel"
]


def detect_skills(text):
    found_skills = []

    text = text.lower()

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def analyze_resume(resume_text, job_description):

    resume_skills = detect_skills(resume_text)
    job_skills = detect_skills(job_description)

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Calculate text similarity
    vectorizer = TfidfVectorizer(stop_words="english")

    try:
        vectors = vectorizer.fit_transform(
            [resume_text, job_description]
        )

        similarity = cosine_similarity(
            vectors[0:1], vectors[1:2]
        )[0][0]

    except ValueError:
        similarity = 0

    # Calculate skill match percentage
    if job_skills:
        skill_score = (
            len(matched_skills) / len(job_skills)
        ) * 100

        final_score = (
            similarity * 60 + (skill_score / 100) * 40
        )

    else:
        skill_score = 0
        final_score = similarity * 100

    final_score = round(final_score)

    # Generate suggestions
    suggestions = []

    if missing_skills:
        suggestions.append(
            "Consider adding relevant missing skills: "
            + ", ".join(missing_skills)
        )

    if len(resume_text.split()) < 100:
        suggestions.append(
            "Your resume content seems short. Add more details "
            "about your projects, education and experience."
        )

    if not resume_skills:
        suggestions.append(
            "Add a clear technical skills section to your resume."
        )

    if not suggestions:
        suggestions.append(
            "Your resume covers the detected job skills. "
            "Keep your project descriptions clear and relevant."
        )

    return {
        "score": final_score,
        "similarity": round(similarity * 100),
        "skill_score": round(skill_score),
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }
