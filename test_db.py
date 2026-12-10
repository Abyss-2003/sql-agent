import json
from db_tools import run_sql, get_schema, clean_sql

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
    assert len(schema.splitlines()) == 11

def test_clean_sql_removes_fences():
    assert clean_sql("```sql\nSELECT 1\n```") == "SELECT 1"


def test_clean_sql_keeps_plain_sql():
    assert clean_sql("SELECT 1") == "SELECT 1"