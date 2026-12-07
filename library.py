class Book:
    def __init__(self,inventory_id,title):
        self.inventory_id = inventory_id
        self.title = title
        self.available = True

class Reader:
    def __init__(self,reader_id,name):
        self.reader_id = reader_id
        self.name = name
        self.books_of_reader = []

class Library:
    def __init__(self):
        self.readers = []
        self.books = []

    def add_book(self,book):
        if book.inventory_id in [book_1.inventory_id for book_1 in self.books]:
            raise ValueError(f'{book} - эта книга уже есть в библиотеке')
        self.books.append(book)


    def register_reader(self,reader):
        if reader.reader_id in [reader_1.reader_id for reader_1 in self.readers]:
            raise ValueError(f'Извинитесь,но {reader}  уже зарегистрирован в этой библиотеке')
        self.readers.append(reader)

    def lend_book(self,inventory_id,reader_id):
        for book in self.books:
            if book.inventory_id == inventory_id:
                book_1 = book
                break
        if not(book_1):
            raise ValueError('Нет такой книги')
        for reader in self.readers:
            if reader.reader_id == reader_id:
                reader_1 = reader
                break
        if not(reader_1):
            raise ValueError('Нет такого читателя')
        if not(book_1.available):
            raise ValueError('Книга сейчас у другого читателя')

        book_1.available = False
        reader_1.books_of_reader.append(book_1)

    def return_book(self,inventory_id,reader_id):
        for book in self.books:
            if book.inventory_id == inventory_id:
                book_2 = book
                break
        for reader in self.readers:
            if reader.reader_id == reader_id:
                reader_2 = reader
                break
        if not(book_2):
            raise ValueError('Нет такой книжки')
        if not(reader_2):
            raise ValueError('Нет читателя,которому нужно вернуть книгу')
        if book_2 not in reader_2.books_of_reader:
            raise ValueError(f'{book_2} эту книгу {reader_2} не брал')
        book_2.available = True
        reader_2.books_of_reader.remove(book_2)

    def available_books(self):
        books_True = []
        for book in self.books:
            if book.available == True:
                books_True.append(book)
        return books_True


library = Library()
book = Book("B1", "Рассказы")
reader = Reader("R1", "Анна")
library.add_book(book)
library.register_reader(reader)
library.lend_book("B1", "R1")
print(book in library.available_books())
library.return_book("B1", "R1")
print(book in library.available_books())

