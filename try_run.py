from db_tools import run_sql

print(run_sql("SELECT COUNT(*) FROM customers"))
print(run_sql("DELETE FROM customers"))
print(run_sql("SELECT 1; DROP TABLE customers"))
print(len(run_sql("SELECT * FROM tracks")))