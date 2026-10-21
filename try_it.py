from db_tools import run_sql

result = run_sql("SELECT * FROM customers WHERE Country = 'Narnia'")
if isinstance(result, str) and result.startswith("ERROR"):
    print("The query failed")
elif result == []:
    print("The query worked but found nothing")
else:
    print("Got rows:", result)