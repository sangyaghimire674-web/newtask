numbers = [1, 2, 3, 4, 5, 6, 7, 8]

for num in numbers:
    print(f"--- Table of {num} ---")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
