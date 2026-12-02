from book import Book


class Library:
    def __init__(self):
        self._books = []
        self._next_book_id = 1

    @property 
    def book_count(self):
        return len(self._books)

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Book must be created with book class.")
        book_id = self._next_book_id
        added_book = {"book" : book, "id": book_id}
        self._books.append(added_book)
        self._next_book_id += 1
        return book_id


    def get_book(self, book_id):
        if not isinstance(book_id, int) or isinstance(book_id, bool):
            raise TypeError("Book ID must be an integer number.")
        if book_id <= 0:
            raise ValueError("Book ID must be greater than zero.")
        for book in self._books:
            if book["id"] == book_id:
                return book["book"]
        raise KeyError("ID is valid but associated book does not exist.")


    def remove_book(self, book_id):
        if not isinstance(book_id, int) or isinstance(book_id, bool):
            raise TypeError("Book ID must be an integer number.")
        if book_id <= 0:
            raise ValueError("Book ID must be greater than zero.")
        for book in self._books:
            if book["id"] == book_id:
                book_removed = book["book"]
                self._books.remove(book)
                return book_removed 
        raise KeyError("ID is valid but associated book does not exist.")


    def list_books(self):
        list_copy = []
        for book in self._books:
            book_copy = book.copy()
            list_copy.append(book_copy)
        return list_copy       