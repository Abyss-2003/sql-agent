from sql_agent import ask

sql, result, attempts = ask("How many customers are from the UK?", max_attempts=3)
print(sql)
print(result)
print("attempts:", attempts)