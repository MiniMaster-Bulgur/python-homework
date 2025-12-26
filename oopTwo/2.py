class Book:
    def __init__(self, title):
        self.title = title


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def list_books(self):
        for book in self.books:
            print(book.title)


lib = Library()
lib.add_book(Book("1984"))
lib.add_book(Book("Мастер и Маргарита"))
lib.list_books()