employees = ["John", "Alice", "John", "Bob", "Alice"]

unique = []

for name in employees:
    if name not in unique:
        unique.append(name)

print("Unique Employees:", unique)