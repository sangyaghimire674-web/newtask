data_list = [10, 20, 30, 40]
running_total = 0

for value in data_list:
    running_total += value
    print(f"Added {value}. Running total is {running_total}.")

print("-" * 30)
print(f"Total Sum: {running_total}")
