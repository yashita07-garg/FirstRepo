class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"{book} added successfully.")

    def display_books(self):
        print("Books:", self.books)

lib = Library()
lib.add_book("Math Book")
lib.display_books()
