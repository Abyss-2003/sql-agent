from ai_client import ask_ai
from db_tools import get_schema, run_sql, clean_sql


def build_prompt(question):
    schema = get_schema()
    return f"""You are an expert SQLite analyst.

Here is the database schema:
{schema}

Write ONE SQLite SELECT query that answers the question below.
Output only the raw SQL query. Do not use markdown, code fences or backticks,
and do not add any explanation or text before or after the query.

Question: {question}"""


def ask(question):
    reply = ask_ai(build_prompt(question))
    sql = clean_sql(reply)
    result = run_sql(sql)
    return sql, result


if __name__ == "__main__":
    sql, result = ask("How many customers are there in each country?")
    print("SQL:", sql)
    print("Result:", result)