customer1 = ["Laptop", "Mouse", "Keyboard"]
customer2 = ["Mouse", "Monitor", "Keyboard"]

common = []

for product in customer1:
    if product in customer2:
        common.append(product)

print("Common Products:", common)