import requests
from django.conf import settings

def optimize_code(code_snippet):
    # Prompt for detecting errors, fixing, optimizing, and explaining
    prompt = f"""
You are a professional AI code assistant.
Detect the programming language of the following code.
Identify any errors or issues, and explain them briefly.
Fix the code, optimize it for performance, readability, and best practices.
Return the output in the following format:

1. Explanation of issues/fixes (short and clear)
2. Optimized and corrected code only

Code to analyze:
{code_snippet}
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
        return data["candidates"][0]["content"]["parts"][0]["text"]

    except Exception as e:
        import traceback
        print("❌ Gemini traceback:\n", traceback.format_exc())
        return f"❌ Gemini API Error: {str(e)}"
