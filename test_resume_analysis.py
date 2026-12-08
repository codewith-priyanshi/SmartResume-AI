
from llm_engine import generate_resume_analysis

resume = """
Python developer with knowledge of Machine Learning,
Pandas, NumPy and Scikit-learn.
Created a Student Marks Prediction project.
"""

job_description = """
We are looking for an AI/ML Engineer.
Required skills: Python, Machine Learning,
NLP, SQL and Scikit-learn.
"""

result = generate_resume_analysis(resume, job_description)

print("\nSMARTRESUME AI - LLM ANALYSIS\n")

if "error" in result:
    print(result["error"])
else:
    for section, content in result.items():
        print(f"\n{section.replace('_', ' ').title()}:")
        print(content)
