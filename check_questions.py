import json
from db_tools import run_sql

with open("questions.json", encoding="utf-8") as f:
    questions = json.load(f)

for q in questions:
    result = run_sql(q["sql"])
    print(q["id"], q["question"])
    if isinstance(result, str):
        print("   PROBLEM:", result)
    else:
        print("   rows:", len(result), "| first:", result[:3])