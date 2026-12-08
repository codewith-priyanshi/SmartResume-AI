
from skills_analyzer import analyze_resume
from hybrid_matcher import calculate_hybrid_score


resume = """
Python developer with knowledge of Machine Learning,
Pandas, NumPy, Scikit-learn and SQL.
Experience in Student Marks Prediction project.
"""

job_description = """
We are looking for an AI/ML Engineer with Python,
Machine Learning, NLP, SQL, data analysis,
Pandas and Scikit-learn knowledge.
"""


# Existing analysis
existing_result = analyze_resume(
    resume,
    job_description
)

# Hybrid analysis
result = calculate_hybrid_score(
    resume,
    job_description,
    existing_result
)

print("\nSMARTRESUME AI - HYBRID MATCHING ENGINE\n")

print("TF-IDF Score:", result["tfidf_score"], "%")
print("Semantic Score:", result["semantic_score"], "%")
print("Skill Matching Score:", result["skill_score"], "%")

print("-----------------------------------")

print("FINAL HYBRID SCORE:", result["hybrid_score"], "%")
