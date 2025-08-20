import requests
from django.conf import settings

def optimize_code(question):
#     prompt = f"""
# You are an AI code assistant.
# Fix and optimize the following {language} code:

# {code}
# """
    prompt= f"""You are an AI code assistant.
Fix and optimize the following Python code:

{question}
"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={settings.GEMINI_API_KEY}"
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()

        data = response.json()
        print(data)
        return data["candidates"][0]["content"]["parts"][0]["text"]
    
    except Exception as e:
        import traceback
        print("❌ Gemini traceback:\n", traceback.format_exc())
        return f"❌ Gemini API Error: {str(e)}"
