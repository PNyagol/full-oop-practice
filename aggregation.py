# a relations where:
# on object (the whole) contains refs of 1/more 
# independent objects (the parts)

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []


    def add_book(self, book):
        self.books.append(book)

    def list_books(self):
        return [f"{book.title} by: {book.author}" for book in self.books]

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

library = Library("Nyagol National Library")

book1 = Book("An Enemy of the People", "Henrik Ibsen")
book2 = Book("I will mary when I want", "Ngugi Thiong'o")
book3 = Book("Real Python", "Peter Nyagol")


library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

print(library.name)
for book in library.list_books():
    print(book)