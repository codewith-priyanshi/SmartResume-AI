
def get_career_recommendations(resume_skills):

    career_roles = {
        "Python Developer": [
            "Python", "SQL", "OOP", "FastAPI",
            "Flask", "Git", "Data Structures"
        ],

        "Data Analyst": [
            "Python", "SQL", "Excel", "Power BI",
            "Pandas", "NumPy", "Data Analysis"
        ],

        "Machine Learning Engineer": [
            "Python", "Machine Learning",
            "Scikit-learn", "Pandas", "NumPy",
            "Deep Learning", "SQL"
        ],

        "Frontend Developer": [
            "HTML", "CSS", "JavaScript",
            "React", "Git", "GitHub"
        ],

        "AI Engineer": [
            "Python", "Artificial Intelligence",
            "Machine Learning", "Deep Learning",
            "NLP", "TensorFlow", "PyTorch"
        ],

        "Backend Developer": [
            "Python", "Java", "SQL", "MySQL",
            "FastAPI", "Flask", "Node.js"
        ]
    }

    recommendations = []

    resume_skills_lower = [
        skill.lower() for skill in resume_skills
    ]

    for role, required_skills in career_roles.items():

        matched = [
            skill for skill in required_skills
            if skill.lower() in resume_skills_lower
        ]

        missing = [
            skill for skill in required_skills
            if skill.lower() not in resume_skills_lower
        ]

        score = round(
            (len(matched) / len(required_skills)) * 100
        )

        recommendations.append({
            "role": role,
            "score": score,
            "matched_skills": matched,
            "missing_skills": missing
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations


def get_learning_roadmap(role):

    roadmaps = {
        "Python Developer": [
            "Strengthen Python fundamentals and OOP",
            "Practice Data Structures and Algorithms",
            "Learn SQL and database connectivity",
            "Build REST APIs using FastAPI",
            "Create and deploy a Python project"
        ],

        "Data Analyst": [
            "Learn Advanced Excel",
            "Practice SQL queries and joins",
            "Learn NumPy and Pandas",
            "Practice Data Visualization",
            "Build a Power BI dashboard"
        ],

        "Machine Learning Engineer": [
            "Strengthen Python and Mathematics",
            "Learn NumPy and Pandas",
            "Study Machine Learning algorithms",
            "Practice Scikit-learn",
            "Build and deploy ML projects"
        ],

        "Frontend Developer": [
            "Learn HTML and CSS",
            "Practice JavaScript",
            "Learn React.js",
            "Understand APIs and Git",
            "Build responsive web projects"
        ],

        "AI Engineer": [
            "Strengthen Python fundamentals",
            "Learn Machine Learning and Deep Learning",
            "Study NLP concepts",
            "Explore TensorFlow or PyTorch",
            "Build AI-based applications"
        ],

        "Backend Developer": [
            "Learn Python or Java fundamentals",
            "Understand OOP and DSA",
            "Learn SQL and MySQL",
            "Build APIs using FastAPI or Flask",
            "Create a backend project"
        ]
    }

    return roadmaps.get(role, [])


def get_skill_recommendations(recommendations):

    if not recommendations:
        return []

    top_role = recommendations[0]

    return {
        "role": top_role["role"],
        "missing_skills": top_role["missing_skills"]
    }
