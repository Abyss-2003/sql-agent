import sqlite3
def run_sql(query):
    conn = sqlite3.connect("chinook.db")
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        return rows
    except Exception as e:
        return f"ERROR: {e}"
    finally:
        conn.close()