
def analyze_skill_gaps(resume_skills, missing_skills):

    high_priority = []
    medium_priority = []
    low_priority = []

    # Remove duplicate skills
    missing_skills = list(set(missing_skills))

    for skill in missing_skills:

        skill_lower = skill.lower()

        # High priority skills
        if skill_lower in [
            "python", "java", "sql", "machine learning",
            "deep learning", "artificial intelligence",
            "data analysis", "javascript", "react"
        ]:
            high_priority.append(skill)

        # Medium priority skills
        elif skill_lower in [
            "pandas", "numpy", "scikit-learn", "nlp",
            "fastapi", "flask", "mysql", "mongodb",
            "power bi", "tableau", "tensorflow", "pytorch"
        ]:
            medium_priority.append(skill)

        # Low priority skills
        else:
            low_priority.append(skill)

    recommendations = []

    for skill in high_priority:
        recommendations.append({
            "skill": skill,
            "priority": "High",
            "recommendation": f"Focus on learning {skill} first. Study its fundamentals and build a practical project."
        })

    for skill in medium_priority:
        recommendations.append({
            "skill": skill,
            "priority": "Medium",
            "recommendation": f"Improve your knowledge of {skill} through tutorials and hands-on practice."
        })

    for skill in low_priority:
        recommendations.append({
            "skill": skill,
            "priority": "Low",
            "recommendation": f"Explore {skill} and learn its basic concepts to strengthen your profile."
        })

    return {
        "high_priority": high_priority,
        "medium_priority": medium_priority,
        "low_priority": low_priority,
        "recommendations": recommendations
    }
