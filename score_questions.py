import json
import time

from sql_agent import ask
from db_tools import run_sql

USE_SCHEMA = False
MAX_ATTEMPTS = 3


def normalize(rows):
    if isinstance(rows, str):
        return None
    fixed = []
    for row in rows:
        fixed.append(tuple(round(v, 2) if isinstance(v, float) else v for v in row))
    return sorted(fixed, key=str)


with open("questions.json", encoding="utf-8") as f:
    questions = json.load(f)

correct = 0
total_attempts = 0
by_level = {}
for q in questions:
    sql, result, attempts = ask(
        q["question"], use_schema=USE_SCHEMA, max_attempts=MAX_ATTEMPTS
    )
    expected = run_sql(q["sql"])
    got = normalize(result)
    ok = got is not None and got == normalize(expected)
    correct += ok
    total_attempts += attempts

    stats = by_level.setdefault(q["difficulty"], [0, 0])
    stats[0] += ok
    stats[1] += 1

    print(q["id"], "PASS" if ok else "FAIL", f"(attempts: {attempts})", "|", q["question"])
    if not ok:
        print("   AI SQL:", sql)
        print("   AI result:", result if isinstance(result, str) else result[:3])
        print("   expected:", expected[:3])
    time.sleep(1)

accuracy = correct / len(questions) * 100
print(f"Config: schema={USE_SCHEMA}, max_attempts={MAX_ATTEMPTS}")
print(f"Score: {correct}/{len(questions)} = {accuracy:.0f}%")
print(f"Total AI calls used: {total_attempts}")
for level, (right, total) in by_level.items():
    print(level, f"{right}/{total}")