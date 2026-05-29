series = [1, 2, 3, 4, 5, 6, 7, 8, 9]
evens = 0
odds = 0

for num in series:
    if num % 2 == 0:
        evens += 1
    else:
        odds += 1

print(f"Even numbers: {evens}")
print(f"Odd numbers: {odds}")
