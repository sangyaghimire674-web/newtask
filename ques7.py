given_list = [3, 2, 1, 4, 5]
reversed_list = []

for i in range(len(given_list) - 1, -1, -1):
    reversed_list.append(given_list[i])

print(f"Reversed list: {reversed_list}")
