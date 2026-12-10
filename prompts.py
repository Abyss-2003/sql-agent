MAX_ROWS_FOR_EXPLANATION = 20


def build_explain_prompt(question, sql, rows):
    shown = rows[:MAX_ROWS_FOR_EXPLANATION]
    note = ""
    if len(rows) > MAX_ROWS_FOR_EXPLANATION:
        note = f"(Showing the first {MAX_ROWS_FOR_EXPLANATION} of {len(rows)} rows.)"
    return f"""A user asked a question about a database.

Question: {question}
SQL that was run: {sql}
Result rows: {shown}
{note}

Answer the question in one or two plain English sentences, using only the rows above.
Do not invent numbers. Do not mention SQL."""