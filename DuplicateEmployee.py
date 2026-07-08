employees = ["John", "Alice", "John", "Bob", "Alice"]

duplicate = []

for name in employees:
    if employees.count(name) > 1 and name not in duplicate:
        duplicate.append(name)

print("Duplicate Employees:", duplicate)