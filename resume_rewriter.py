
import requests
import json


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:3b"


def rewrite_resume_bullet(original_text, job_description=""):

    if not original_text.strip():
        return {
            "error": "Please enter a resume sentence."
        }

    prompt = f"""
    You are an expert professional resume writer.

    Rewrite the following resume statement into a professional,
    clear and ATS-friendly resume bullet point.

    ORIGINAL STATEMENT:
    {original_text}

    JOB DESCRIPTION:
    {job_description}

    Rules:
    1. Use strong action verbs.
    2. Make the sentence concise and professional.
    3. Include relevant keywords from the job description naturally.
    4. Do not invent achievements, numbers, skills or experience.
    5. Preserve the original meaning.
    6. If information is missing, do not make it up.

    Return valid JSON only:

    {{
        "original_text": "Original sentence",
        "improved_text": "Improved professional bullet point",
        "explanation": "Explain briefly what was improved"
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
            "error": "AI response timed out. Please try again."
        }

    except (ValueError, KeyError, requests.exceptions.RequestException) as error:

        return {
            "error": f"Resume Rewriter Error: {str(error)}"
        }
