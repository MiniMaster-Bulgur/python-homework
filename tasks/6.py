books = {}

while True:
    line = input()
    if line == "":
        break

    parts = line.split(":")
    author = parts[0].strip()
    title = parts[1].strip()

    if author not in books:
        books[author] = title

print(books)
