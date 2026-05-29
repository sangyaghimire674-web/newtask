start_range = 1
end_range = 10
even_sum = 0

for num in range(start_range, end_range + 1):
    if num % 2 == 0:
        even_sum += num

print(f"Sum of even numbers: {even_sum}")
