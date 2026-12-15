import sqlite3
import re
MAX_ROWS = 500


def run_sql(query):
    ok, reason = is_safe(query)
    if not ok:
        return f"ERROR: blocked ({reason})"

    conn = sqlite3.connect("file:chinook.db?mode=ro", uri=True)
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchmany(MAX_ROWS)
    except Exception as e:
        return f"ERROR: {e}"
    finally:
        conn.close()

def get_schema(db_path="chinook.db"):
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        )
        tables = [row[0] for row in cursor.fetchall()]
        lines = []
        for table in tables:
            cursor.execute(f"PRAGMA table_info({table})")
            columns = [col[1] for col in cursor.fetchall()]
            lines.append(f"{table}({', '.join(columns)})")
        return "\n".join(lines)
    finally:
        conn.close()

def clean_sql(text):
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        lines = lines[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines)
    return text.strip()

def is_error(result):
    return isinstance(result, str) and result.startswith("ERROR")

BLOCKED_WORDS = [
    "insert", "update", "delete", "drop", "alter", "create",
    "replace", "attach", "detach", "pragma", "vacuum", "reindex",
]


def is_safe(sql):
    text = sql.strip()
    if not text:
        return False, "empty query"

    no_strings = re.sub(r"'[^']*'", "''", text)
    if "--" in no_strings or "/*" in no_strings:
        return False, "comments are not allowed"

    body = no_strings.rstrip(";").strip()
    if not body:
        return False, "empty query"
    if ";" in body:
        return False, "only one statement is allowed"

    first_word = body.split()[0].lower()
    if first_word not in ("select", "with"):
        return False, "only SELECT queries are allowed"

    for word in BLOCKED_WORDS:
        if re.search(rf"\b{word}\b", body, re.IGNORECASE):
            return False, f"'{word}' is not allowed"

    return True, ""

def get_values(table, column, limit=30):
    tables = [line.split("(")[0] for line in get_schema().splitlines()]
    if table not in tables:
        return []
    conn = sqlite3.connect("file:chinook.db?mode=ro", uri=True)
    try:
        cursor = conn.cursor()
        cursor.execute(f"PRAGMA table_info({table})")
        columns = [col[1] for col in cursor.fetchall()]
        if column not in columns:
            return []
        cursor.execute(
            f"SELECT DISTINCT {column} FROM {table} "
            f"WHERE {column} IS NOT NULL ORDER BY {column} LIMIT {limit + 1}"
        )
        values = [row[0] for row in cursor.fetchall()]
        if len(values) > limit:
            return []
        return values
    finally:
        conn.close()


HINT_COLUMNS = [
    ("customers", "Country"),
    ("customers", "State"),
    ("invoices", "BillingCountry"),
    ("genres", "Name"),
    ("media_types", "Name"),
    ("playlists", "Name"),
    ("employees", "Title"),
]


def get_value_hints():
    hints = []
    for table, column in HINT_COLUMNS:
        values = get_values(table, column)
        if values:
            hints.append(f"{table}.{column}: {', '.join(values)}")
    return "\n".join(hints)