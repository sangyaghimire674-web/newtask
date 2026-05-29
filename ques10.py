given_string = "Hello World"
vowels = "aeiouAEIOU"
result = ""

for char in given_string:
    if char not in vowels:
        result += char
        print(result)
