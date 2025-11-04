import os
import requests
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def ask_gemini(prompt: str, max_tokens: int = 300):
    """
    Placeholder glue function. Replace with real Gemini SDK/API call.
    For now returns a mocked response or raises if key not present.
    """
    if not GEMINI_API_KEY:
        # return canned analysis for dev
        return {"text": f"[Mocked Gemini reply] Summary for: {prompt[:150]}"}
    # Example: The real Gemini call may use HTTPs with headers
    url = "https://api.fake-gemini.com/v1/generate"  # placeholder
    headers = {"Authorization": f"Bearer {GEMINI_API_KEY}"}
    json = {"prompt": prompt, "max_tokens": max_tokens}
    resp = requests.post(url, headers=headers, json=json, timeout=10)
    resp.raise_for_status()
    return resp.json()
