given_list = [1, 2, 3, 4, 5]
odds = []
evens = []

for num in given_list:
    if num % 2 == 0:
        evens.append(num)
    else:
        odds.append(num)

print(f"Evens: {evens}")
print(f"Odds: {odds}")
