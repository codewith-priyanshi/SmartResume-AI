
import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen2.5:3b",
    "prompt": "You are an AI resume expert. Explain how to improve a resume for a Machine Learning Engineer job.",
    "stream": False
}

try:
    response = requests.post(url, json=data, timeout=180)

    if response.status_code == 200:
        result = response.json()
        print("\nAI RESPONSE:\n")
        print(result["response"])
    else:
        print("Error:", response.text)

except requests.exceptions.RequestException as e:
    print("Connection Error:", e)
