input_string = "Python 3.10"
digits = 0
letters = 0

for char in input_string:
    if char.isdigit():
        digits += 1
    elif char.isalpha():
        letters += 1

print(f"Digits: {digits}, Letters: {letters}")
