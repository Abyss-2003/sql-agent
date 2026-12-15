from db_tools import get_values

print(len(get_values("customers", "Country")))
print(get_values("customers", "Country")[-3:])
print(get_values("customers", "City"))