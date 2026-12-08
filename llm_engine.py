import requests
import json


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:3b"


def generate_resume_analysis(resume_text, job_description, hybrid_result=None):

    hybrid_information = "Hybrid matching scores are not available."

    if hybrid_result:
        hybrid_information = f"""
        HYBRID MATCHING RESULTS:

        Final Hybrid Score: {hybrid_result.get('hybrid_score', 'N/A')}%
        TF-IDF Score: {hybrid_result.get('tfidf_score', 'N/A')}%
        Semantic Score: {hybrid_result.get('semantic_score', 'N/A')}%
        Skill Matching Score: {hybrid_result.get('skill_score', 'N/A')}%

        Use these scores to explain the candidate's actual job match.
        Do not change or invent these numerical scores.
        """

    prompt = f"""
    You are an expert AI Resume Analyst and Career Advisor.

    Analyze the candidate's resume according to the given job description.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    {hybrid_information}

    Provide a detailed but accurate analysis.

    Explain:
    1. Why the candidate received this matching score.
    2. How well the candidate's skills match the job.
    3. Whether semantic similarity and skill matching indicate
       different strengths or weaknesses.
    4. Which important skills are missing.
    5. How the candidate can improve their resume.

    Return your response in valid JSON format with these keys:

    {{
        "resume_summary": "Short summary of the candidate",
        "job_match_analysis": "Explain the job match using the actual hybrid scores",
        "strengths": ["strength 1", "strength 2"],
        "weaknesses": ["weakness 1", "weakness 2"],
        "missing_skills": ["skill 1", "skill 2"],
        "improvement_suggestions": ["suggestion 1", "suggestion 2"],
        "interview_questions": ["question 1", "question 2"]
    }}

    Important rules:
    - Do not invent qualifications, skills or experience.
    - Do not modify the provided matching scores.
    - Clearly mention when information is missing.
    - Keep suggestions practical and relevant to the job.
    - Return JSON only.
    """

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "format": "json",
                "stream": False,
                "options": {
                    "temperature": 0.2
                }
            },
            timeout=300
        )

        response.raise_for_status()

        result = response.json()
        ai_response = result["message"]["content"]

        return json.loads(ai_response)

    except requests.exceptions.ConnectionError:
        return {
            "error": "Ollama is not running. Please start Ollama."
        }

    except requests.exceptions.Timeout:
        return {
            "error": "Model response timed out. Please try again."
        }

    except (ValueError, KeyError, requests.exceptions.RequestException) as error:
        return {
            "error": f"LLM Analysis Error: {str(error)}"
        }
