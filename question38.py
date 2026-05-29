total_sum = 0
for num in range(3, 100):
    if num % 3 == 0 or num % 5 == 0:
        total_sum += num

print(f"Sum of multiples of 3 or 5: {total_sum}")
