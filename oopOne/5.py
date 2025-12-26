class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_info(self):
        print("Книга:", self.title, "Автор:", self.author, "Год:", self.year)


b = Book("Война и мир", "Толстой", 1869)
b.get_info()
