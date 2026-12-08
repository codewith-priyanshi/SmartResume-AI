
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:3b"


def generate_resume_summary(resume_text, job_description=""):

    if not resume_text.strip():
        return {"error": "Please provide resume text."}

    prompt = f"""
    You are a professional ATS resume writer.

    CANDIDATE RESUME:
    {resume_text}

    TARGET JOB DESCRIPTION:
    {job_description}

    Generate a professional and accurate resume summary.

    STRICT ACCURACY RULES:

    1. Use ONLY information present in the candidate's resume.
    2. Copy university names exactly as written.
    3. Never invent or modify university names.
    4. Copy degree names and CGPA exactly as written.
    5. Never assume work experience.
    6. If the candidate is a fresher, describe them as a fresher.
    7. Mention actual projects from the resume.
    8. Mention only verified technical skills from the resume.
    9. Do not add skills just because they appear in the job description.
    10. Do not invent achievements, certifications or qualifications.
    11. If information is unclear, omit it.
    12. Write a concise summary of 3-5 sentences.
    13. Do not start with phrases like:
    "Accurate professional summary:"
    "Professional Summary:"
    "Here is your summary:"
    14. Start directly with the candidate's introduction.

    KEY STRENGTHS:
    - Include specific programming languages.
    - Include actual frameworks and libraries.
    - Include relevant machine learning skills.
    - Include actual project experience.
    - Avoid generic phrases like Technical Proficiency.

    HEADLINE:
    - Create a short, professional job-oriented headline.
    - Prefer this format:
      Aspiring AI/ML Engineer | Python | Machine Learning
    - Do not claim professional experience without evidence.

    Return valid JSON only:

    {{
        "professional_summary": "Accurate professional summary",
        "key_strengths": [
            "Verified skill 1",
            "Verified skill 2",
            "Relevant project"
        ],
        "suggested_headline": "Professional headline"
    }}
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
                    "temperature": 0.1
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
            "error": "AI response timed out. Please try again."
        }

    except (ValueError, KeyError, requests.exceptions.RequestException) as error:
        return {
            "error": f"Summary Generator Error: {str(error)}"
        }
