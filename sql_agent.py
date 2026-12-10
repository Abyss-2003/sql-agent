from ai_client import ask_ai
from db_tools import get_schema, run_sql, clean_sql, is_error

FORMAT_RULE = (
    "Output only the raw SQL query. Do not use markdown, code fences or "
    "backticks, and do not add any explanation or text before or after the query."
)


def build_prompt(question, use_schema=True):
    if use_schema:
        context = f"Here is the database schema:\n{get_schema()}"
    else:
        context = "The database is a SQLite database for an online music store."
    return f"""You are an expert SQLite analyst.

{context}

Write ONE SQLite SELECT query that answers the question below.
{FORMAT_RULE}

Question: {question}"""


def build_retry_prompt(original_prompt, sql, error):
    return f"""{original_prompt}

Your previous attempt was:
{sql}

It failed with this error:
{error}

Write a corrected SQLite SELECT query. {FORMAT_RULE}"""


def ask(question, use_schema=True, max_attempts=1):
    prompt = build_prompt(question, use_schema)
    for attempt in range(1, max_attempts + 1):
        reply = ask_ai(prompt)
        sql = clean_sql(reply)
        result = run_sql(sql)
        if not is_error(result):
            break
        prompt = build_retry_prompt(build_prompt(question, use_schema), sql, result)
    return sql, result, attempt


if __name__ == "__main__":
    sql, result, attempts = ask("How many customers are there in each country?", max_attempts=3)
    print("SQL:", sql)
    print("Result:", result)
    print("Attempts:", attempts)