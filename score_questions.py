import json
import time

from sql_agent import ask
from db_tools import run_sql

def normalize(rows):
    if isinstance(rows,str):
        return None
    fixed = []
    for row in rows:
        fixed.append(tuple(round(v,2) if isinstance(v,float) else v for v in row))
    return sorted(fixed, key=str)

with open("questions.json", encoding="utf-8") as f:
    questions = json.load(f)

correct = 0
by_level = {}
for q in questions:
    sql, result = ask(q["question"])
    expected = run_sql(q["sql"])
    got = normalize(result)
    ok = got is not None and got == normalize(expected)
    correct += ok

    print(q["id"], "PASS" if ok else "FAIL","|",q["question"])
    if not ok:
        print("  AI SQL:", sql)
        print("  AI result", result if isinstance(result, str) else result[:3])
        print("  expected:", expected[:3])
    time.sleep(1)
accuracy = correct / len(questions) * 100
print(f"Score: {correct}/{len(questions)} = {accuracy:.0f}%")
for level, (right, total) in by_level.items():
    print(level, f"{right}/{total}")