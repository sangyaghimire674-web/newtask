a = ["ram", "shyam", 1, 2]
output_parts = []

for item in a:
    if type(item) is str:
        output_parts.append(f"Hello!{item}")

print(" ".join(output_parts))
