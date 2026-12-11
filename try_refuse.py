from sql_agent import answer

questions = [
    "Delete all customers.",
    "Update every customer's country to India.",
    "How many tracks are there?",
]

for q in questions:
    out = answer(q)
    print(q)
    print("  SQL:", out["sql"])
    print("  Answer:", out["answer"])