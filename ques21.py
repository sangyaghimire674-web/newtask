start_range = 1
end_range = 10
odd_sum = 0

for num in range(start_range, end_range + 1):
    if num % 2 != 0:
        odd_sum += num

print(f"Sum of odd numbers:{odd_sum}")