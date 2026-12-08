from book import Book


class Library:
    def __init__(self):
        self._books = []
        self._next_book_id = 1

    @property 
    def book_count(self):
        return len(self._books)

    @property
    def next_book_id(self):
        return self._next_book_id

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Book must be created with book class.")
        if self.find_book_by_isbn(book.isbn) is not None:
            raise ValueError("Book's ISBN already in the library.")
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

    def list_books(self, sort_by="title"):
        list_copy = []
        no_genres_list = []
        if not isinstance(sort_by, str):
            raise TypeError("Sort by must use a string value.")
        if sort_by != "title" and sort_by != "author" and sort_by != "genre":
            raise ValueError("Sort can be done by title, author or genre.")
        if sort_by == "title":
            for book in self._books:
                book_copy = book.copy()
                list_copy.append(book_copy)
            list_copy = sorted(list_copy, key=lambda entry: entry["book"].title.lower())
        if sort_by == "author":
            for book in self._books:
                book_copy = book.copy()
                list_copy.append(book_copy)
            list_copy = sorted(list_copy, key=lambda entry: (entry["book"].author.lower(), entry["book"].title.lower()))
        if sort_by == "genre":
            for book in self._books:
                book_copy = book.copy()
                if len(book["book"].genres) != 0:
                    list_copy.append(book_copy)
                else:
                    no_genres_list.append(book_copy)
            list_copy = sorted(list_copy, key=lambda entry: (min(entry["book"].genres, key=str.lower).lower(), entry["book"].title.lower()))
            no_genres_list = sorted(no_genres_list, key=lambda entry: entry["book"].title.lower())  
            list_copy += no_genres_list                     
        return list_copy       

    def _isbn_comparison_key(self, isbn):
        new_isbn = isbn
        if isbn is not None:
            if len(isbn) != 13:
                new_isbn = isbn[:-1]
                new_isbn = "978" + new_isbn
                weight = 1
                sum_digits = 0
                for digit in new_isbn:
                    sum_digits += int(digit)*weight
                    if weight == 1:
                        weight += 2
                    else:
                        weight -= 2
                control_digit = str((10 - (sum_digits % 10)) % 10)
                new_isbn = new_isbn + control_digit
        return new_isbn

    def find_book_by_isbn(self, isbn):
        found_book = None
        key = self._isbn_comparison_key(isbn)
        if isbn is not None:
            for book in self._books:
                if self._isbn_comparison_key(book["book"].isbn) == key:
                    found_book = {"id" : book["id"], "book" : book["book"]}
        return found_book

    def find_possible_duplicates(self, book):
        correspondences = []
        if not isinstance(book, Book):
            raise TypeError("Book must be provided with book class.")
        for lib_book in self._books:
            if (lib_book["book"].isbn is None) or (book.isbn is None):
                if lib_book["book"].title.strip().lower() == book.title.strip().lower() and lib_book["book"].author.strip().lower() == book.author.strip().lower() and lib_book["book"].publisher.strip().lower() == book.publisher.strip().lower():
                    duplicated_book = lib_book.copy()
                    correspondences.append(duplicated_book)
        return correspondences

    def find_other_editions(self, book):
        correspondences = []
        if not isinstance(book, Book):
            raise TypeError("Book must be provided with book class.")
        book_isbn = self._isbn_comparison_key(book.isbn)
        if book_isbn is not None:
            for lib_book in self._books:
                lib_book_isbn = self._isbn_comparison_key(lib_book["book"].isbn)
                if lib_book_isbn is not None and lib_book_isbn != book_isbn:
                    if lib_book["book"].title.strip().lower() == book.title.strip().lower() and lib_book["book"].author.strip().lower() == book.author.strip().lower():
                        duplicated_book = lib_book.copy()
                        correspondences.append(duplicated_book)
        return correspondences

    def find_books_by_title(self, text):
        correspondences = []
        if not isinstance(text, str):
            raise TypeError("Title must be a string.")
        title = text.strip().lower()
        if title == "":
            raise ValueError("Title can't be empty or only a space.")
        for book in self._books:
            if title in book["book"].title.lower():
                duplicated_book = book.copy()
                correspondences.append(duplicated_book)
        return correspondences

    def find_books_by_author(self, text):
        correspondences = []
        if not isinstance(text, str):
            raise TypeError("Author must be a string.")
        author = text.strip().lower()
        if author == "":
            raise ValueError("Author can't be empty or only a space.")
        for book in self._books:
            if author in book["book"].author.lower():
                duplicated_book = book.copy()
                correspondences.append(duplicated_book)
        return correspondences    

    def filter_books_by_status(self, status):
        correspondences = []
        if not isinstance(status, str):
            raise TypeError("Status must be a string.")
        if status not in ["Unread", "Reading", "Read"]:
            raise ValueError("Reading status is not valid.")
        for book in self._books:
            if book["book"].status == status:
                found_book = book.copy()
                correspondences.append(found_book)
        return correspondences

    def search_books(self, title=None, author=None, status=None):
        n_criteria = 0
        book_list = []
        list_to_append = []
        title_list = []
        author_list = []
        status_list = []
        if title is not None:
            n_criteria += 1
            title_list = self.find_books_by_title(title)
        if author is not None:
            n_criteria += 1
            author_list = self. find_books_by_author(author)
        if status is not None:
            n_criteria += 1
            status_list = self.filter_books_by_status(status)
        filtered_list = title_list + author_list + status_list
        if n_criteria == 0:
            for book in self._books:
                book_copy = book.copy()
                book_list.append(book_copy)
            book_list = sorted(book_list, key=lambda entry: entry["book"].title.lower())
        if n_criteria == 1:
            for book in filtered_list:
                book_list.append(book)
            book_list = sorted(book_list, key=lambda entry: entry["book"].title.lower())
        if n_criteria == 2:
            for book in filtered_list:
                if filtered_list.count(book) == 2:
                    if book not in book_list:
                        book_list.append(book)
            book_list = sorted(book_list, key=lambda entry: entry["book"].title.lower())
            for book in filtered_list:
                if filtered_list.count(book) == 1:
                    list_to_append.append(book)
            list_to_append = sorted(list_to_append, key=lambda entry: entry["book"].title.lower())
            book_list = book_list + list_to_append
        if n_criteria == 3:
            for book in filtered_list:
                if filtered_list.count(book) == 3:
                    if book not in book_list:
                        book_list.append(book)
            book_list = sorted(book_list, key=lambda entry: entry["book"].title.lower())
            for book in filtered_list:
                if filtered_list.count(book) == 2:
                    if book not in list_to_append:
                        list_to_append.append(book)
            list_to_append = sorted(list_to_append, key=lambda entry: entry["book"].title.lower())
            book_list += list_to_append
            list_to_append = []
            for book in filtered_list:
                if filtered_list.count(book) == 1:
                    list_to_append.append(book)
            list_to_append = sorted(list_to_append, key=lambda entry: entry["book"].title.lower())
            book_list += list_to_append
        return book_list

    def restore_books(self, books, next_book_id):
        """Restore original IDs and the next ID after validation; leave existing state unchanged on error."""
        safe_list = []
        if not isinstance(next_book_id, int) or isinstance(next_book_id, bool):
            raise TypeError("Next book id must be an integer number.")
        if next_book_id <= 0:
            raise ValueError("Id must be a positive number.")
        if not isinstance(books, list):
            raise TypeError("Books must be provided as list type.")
        for book in books:
            if not isinstance(book, dict):
                raise TypeError("Each book must be provided as dictionary type.")
            if "id" not in book or "book" not in book:
                raise ValueError("Each book must contain id and book keys.")
            if not isinstance(book["id"], int) or isinstance(book["id"], bool):
                raise TypeError("Each id must be an integer number.")
            if book["id"] <= 0:
                raise ValueError("Each id must be a positive number.")
            if not isinstance(book["book"], Book):
                raise TypeError("Each book must be a class Book object.")
            for safe_book in safe_list:
                if book["id"] == safe_book["id"]:
                    raise ValueError(f"ID already present in the library: {book["id"]!r}.")
                if self._isbn_comparison_key(book["book"].isbn) is not None:
                    if self._isbn_comparison_key(book["book"].isbn) == self._isbn_comparison_key(safe_book["book"].isbn):
                        raise ValueError(f"ISBN already present in the library: {book["book"].isbn!r}.")
            if book["id"] >= next_book_id:
                raise ValueError("Book id can't be greater than or euqual to next book id.")
            safe_list.append(book.copy())
        self._books = safe_list
        self._next_book_id = next_book_id

    def reading_summary(self):
        summary = {"Unread" : 0, "Reading" : 0, "Read" : 0}
        for book in self._books:
            summary[book["book"].status] += 1
        return summary


        
        