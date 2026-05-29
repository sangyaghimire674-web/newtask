bad_chars = [';', ':', '!', '*']
string = "py;th* o:n ! ;py * t*h:o ! n"
clean_string = ""

for char in string:
    if char not in bad_chars and char != " ":
        clean_string += char

print(clean_string)
