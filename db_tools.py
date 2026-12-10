import sqlite3
def run_sql(query):
    conn = sqlite3.connect("file:chinook.db?mode=ro", uri=True)
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        return rows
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