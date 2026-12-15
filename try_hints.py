from db_tools import get_value_hints

text = get_value_hints()
print(text)
print()
print("lines:", len(text.splitlines()), "characters:", len(text))