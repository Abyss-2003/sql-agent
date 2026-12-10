import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()
client = genai.Client()

MODEL = "gemini-3.5-flash-lite"


def ask_ai(prompt, retries=6):
    for attempt in range(retries):
        try:
            response = client.models.generate_content(model=MODEL, contents=prompt)
            return response.text
        except Exception as e:
            code = getattr(e, "code", None)
            permanent = isinstance(e, errors.APIError) and code not in (429, 500, 503)
            if permanent or attempt == retries - 1:
                raise
            wait = 2 ** (attempt + 1)
            print(f"  (Problem: {type(e).__name__}. Retrying in {wait}s...)")
            time.sleep(wait)