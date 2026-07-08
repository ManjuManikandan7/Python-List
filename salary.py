salaries = [25000, 40000, 35000, 50000, 45000]

highest = salaries[0]

for salary in salaries:
    if salary > highest:
        highest = salary

print("Highest Salary:", highest)