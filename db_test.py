import sqlite3

conn=sqlite3.connect("chinook.db")
cursor=conn.cursor()

query = """
SELECT c.FirstName, c.LastName, SUM(i.Total) AS total_spent
FROM customers c
JOIN invoices i ON c.CustomerId = i.CustomerId
GROUP BY c.CustomerId
ORDER BY total_spent DESC
LIMIT 5
"""
cursor.execute(query)
rows = cursor.fetchall()
print(len(rows))
for first, last, spent in rows:
    print(f"{first} {last}: {spent}")

conn.close()