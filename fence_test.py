import json
import time

from ai_client import ask_ai
from db_tools import get_schema

OLD_RULE = "Return only the SQL, with no explanation."
NEW_RULE = (
    "Output only the raw SQL query. Do not use markdown, code fences or "
    "backticks, and do not add any explanation or text before or after the query."
)


def make_prompt(question, rule):
    return f"""You are an expert SQLite analyst.

Here is the database schema:
{get_schema()}

Write ONE SQLite SELECT query that answers the question below.
{rule}

Question: {question}"""


with open("questions.json", encoding="utf-8") as f:
    questions = json.load(f)

questions = questions[:5]

for name, rule in [("old", OLD_RULE), ("new", NEW_RULE)]:
    fences = 0
    for q in questions:
        reply = ask_ai(make_prompt(q["question"], rule))
        print(f"  {name}: question {q['id']} done")
        if reply.strip().startswith("```"):
            fences += 1
        time.sleep(1)
    print(f"{name} prompt: {fences}/{len(questions)} replies had a fence")