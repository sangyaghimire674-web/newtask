# Prints descending sequence from 105 down to 7 stepping by -7
output_list = []
for num in range(105, 6, -7):
    output_list.append(str(num))

print(" ".join(output_list[:2]) + " ------- " + output_list[-1])
