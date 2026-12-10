class Book:
    # __init__ is called when a new object is created
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # __str__ is called by print() and str()
    def __str__(self):
        return "Book: " + self.title + ", author: " + self.author

book = Book("Kobzar", "Taras Shevchenko")
print(book.title)
print(book.author)
print(book)
print(str(book))
