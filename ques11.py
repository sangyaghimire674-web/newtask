given_input = 'Loops are Fun'
vowels_count = 0
consonants_count = 0

vowels_set = "aeiouAEIOU"

for char in given_input:
    if char.isalpha():  # Ignore spaces and special characters
        if char in vowels_set:
            vowels_count += 1
        else:
            consonants_count += 1

print(f"vowels: {vowels_count}")
print(f"consonants: {consonants_count}")
