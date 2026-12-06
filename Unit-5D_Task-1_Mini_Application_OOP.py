class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully")

    def display_books(self):
        print("Available Books:")
        for book in self.books:
            print(book)

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print("Book issued:", book)
        else:
            print("Book not available")

l = Library()

l.add_book("Python")
l.add_book("Java")
l.display_books()
l.issue_book("Python")
l.display_books()