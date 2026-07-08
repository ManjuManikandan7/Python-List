roll_numbers = [1, 2, 3, 4, 6, 7, 8]

n = 8  

expected_sum = n * (n + 1) // 2
actual_sum = sum(roll_numbers)

missing_roll = expected_sum - actual_sum

print("Missing Roll Number:", missing_roll)