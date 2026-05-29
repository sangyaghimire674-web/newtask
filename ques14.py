given_list = [1, 2, 3, 4, "a", "b"]
integers = []
strings = []

for item in given_list:
    if type(item) is int:
        integers.append(item)
    elif type(item) is str:
        strings.append(item)

print("Integers:", integers)
print("Strings:", strings)
