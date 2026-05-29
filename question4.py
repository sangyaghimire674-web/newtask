chapter_page_counts = [45, 30, 50, 40]

print("--- Book Chapter Summary ---")
for index, pages in enumerate(chapter_page_counts, start=1):
    print(f"Chapter {index} has {pages} pages.")
