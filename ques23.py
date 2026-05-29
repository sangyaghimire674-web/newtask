given_string = "Hello World From Python"
space_count = 0

for char in given_string:
    if char == " ":
        space_count += 1

print(f"Spaces counted: {space_count}")
