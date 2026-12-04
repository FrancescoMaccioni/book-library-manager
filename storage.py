from decimal import Decimal
from book import Book


def book_to_dict(book):
    if book.rating is None:
        rating = None
    else:
        rating = str(book.rating.quantize(Decimal("0.01")))
    dictionary = {"title" : book.title,
                  "author" : book.author,
                  "publisher" : book.publisher,
                  "status" : book.status,
                  "pages" : book.pages,
                  "isbn" : book.isbn,
                  "genres" : book.genres,
                  "rating" : rating,
                  "notes" : book.notes
                  }
    return dictionary


def rating_from_storage(rating):
    if not isinstance(rating, str) and rating is not None:
        raise TypeError("Rating must be a string or None.")
    if rating is not None:
        book_rating = rating.split(".")
        if len(book_rating) != 2:
            raise ValueError("Rating must be provided with whole and decimal part.")
        if book_rating[0] == "":
            raise ValueError("Whole part can't be empty.")
        else:
            for char in book_rating[0]:
                if char not in "0123456789":
                    raise ValueError("Rating must be provided with a valid whole part.")
        whole = int(book_rating[0])            
        if book_rating[1] not in ["00", "50", "15", "85"]:
            raise ValueError("Rating must be provided with a valid decimal part.")
        if book_rating[1] == "15":
            decimal = "+"
        elif book_rating[1] == "85":
            decimal = "-"
            whole += 1
        elif book_rating[1] == "50":
            decimal = ".5"
        else:
            decimal = ""
        if whole < 1 or whole > 10:
            raise ValueError("Rating must be between 1 and 10.")
        if whole == 1 and decimal == "-":
            raise ValueError("Rating can't be less than 1.")
        if whole == 10 and decimal in ["+", ".5"]:
            raise ValueError("Rating can't be more than 10.")
        return str(whole) + decimal
    return rating    


def book_from_dict(dictionary):
    if not isinstance(dictionary, dict):
        raise TypeError("Dictionary must be provided as dictionary type.")
    keys = ["title", "author", "publisher", "status", "pages", "isbn", "genres", "rating", "notes"]
    for key in keys:
        if key not in dictionary:
            raise ValueError(f"Missing key: {key!r}.")
    rating = rating_from_storage(dictionary["rating"])
    book = Book(dictionary["title"],
                dictionary["author"],
                dictionary["publisher"],
                dictionary["pages"],
                dictionary["status"],
                dictionary["isbn"],
                dictionary["genres"],
                rating)
    book.restore_notes(dictionary["notes"])
    return book


def library_to_dict(library):
    books = []
    next_book_id = library.next_book_id
    for elem in library.list_books():
        book = {"id" : elem["id"], "book" : book_to_dict(elem["book"])}
        books.append(book)
    return {"books" : books, "next_book_id" : next_book_id}