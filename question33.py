first_list = [1, "hello", 3.14, True]
second_list = []

for item in first_list:
    second_list.append(type(item))

print(second_list)