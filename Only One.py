customer1 = ["Laptop", "Mouse", "Keyboard"]
customer2 = ["Mouse", "Monitor", "Keyboard"]

only_customer2 = []

for product in customer2:
    if product not in customer1:
        only_customer2.append(product)

print("Only Customer 2 Products:", only_customer2)