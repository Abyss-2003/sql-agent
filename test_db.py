import json
from db_tools import run_sql, get_schema

def test_bad_sql_returns_error():
    result = run_sql("SELEC 1")
    assert result.startswith("ERROR")

def test_all_gold_queries_run():
    with open("questions.json", encoding="utf-8") as f:
        questions = json.load(f)
    for q in questions:
        result = run_sql(q["sql"])
        assert not isinstance(result, str), f"Question {q['id']} failed"

def test_schema_has_11_tables():
    schema = get_schema()
    assert len(schema.splitlines()) == 12