customer_ids = [101, 102, 103, 101, 104, 102]

unique = []

for id in customer_ids:
    if id not in unique:
        unique.append(id)

print("Unique Customer IDs:", unique)