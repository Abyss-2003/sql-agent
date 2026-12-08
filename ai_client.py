from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

MODEL = "gemini-3.7-flash"


def ask_ai(prompt):
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text