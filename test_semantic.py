
from semantic_matcher import calculate_semantic_similarity

resume = """
Python developer with experience in machine learning,
data analysis, Pandas, NumPy and Scikit-learn.
"""

job_description = """
We need an AI engineer who can develop machine learning
solutions, analyze datasets and build predictive models
using Python.
"""

result = calculate_semantic_similarity(
    resume,
    job_description
)

print("\nSMARTRESUME AI - SEMANTIC MATCHING\n")

print("Semantic Similarity Score:", result["score"], "%")
print("Status:", result["message"])
