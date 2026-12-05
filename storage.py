from decimal import Decimal
from book import Book
from library import Library
import json
import os
import csv


def book_to_dict(book):
    """Return JSON-compatible book data, preserving note dates and exact ratings."""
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
    """Validate a stored rating and convert it to Book's accepted input format."""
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
    """Reconstruct a Book from stored data, including its rating and dated notes."""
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
    """Return JSON-compatible collection entries and the next available book ID."""
    books = []
    next_book_id = library.next_book_id
    for elem in library.list_books():
        book = {"id" : elem["id"], "book" : book_to_dict(elem["book"])}
        books.append(book)
    return {"books" : books, "next_book_id" : next_book_id}


def library_from_dict(dictionary):
    """Return a reconstructed Library and positional errors for rejected records."""
    if not isinstance(dictionary, dict):
        raise TypeError("Dictionary must be provided as dictionary type.")
    if "books" not in dictionary or "next_book_id" not in dictionary:
        raise ValueError("Dictionary must be provided with books and next_book_id keys.")
    if not isinstance(dictionary["books"], list):
        raise TypeError("Books in dictionary must be provided as list.")
    if not isinstance(dictionary["next_book_id"], int) or isinstance(dictionary["next_book_id"], bool):
        raise TypeError("Next id in dictionary must be provided as integer.")
    if dictionary["next_book_id"] <= 0:
        raise ValueError("Next id must be a positive number.")
    library = Library()
    library.restore_books([], dictionary["next_book_id"])
    valid_list = []
    error_list = []
    record_index = 1
    for book in dictionary["books"]:
        try:
            if not isinstance(book, dict):
                raise TypeError("Each entry must be provided as dictionary type.")
            if "id" not in book or "book" not in book:
                raise ValueError("Each book must be provided with book and id keys.")
            if not isinstance(book["id"], int) or isinstance(book["id"], bool):
                raise TypeError("Each book id must be provided as integer.")
            if book["id"] <= 0:
                raise ValueError("Each book id must be a positive number.")
            valid_book = book_from_dict(book["book"])
            valid = {"id" : book["id"], "book" : valid_book}
            # Validate a separate candidate list before accepting the record.
            candidate_list = valid_list.copy()
            candidate_list.append(valid)
            library.restore_books(candidate_list, dictionary["next_book_id"])
            valid_list.append(valid)
        except TypeError as error:
            error = {"position" : record_index, "reason" : str(error)}
            error_list.append(error)
        except ValueError as error:
            error = {"position" : record_index, "reason" : str(error)}
            error_list.append(error)
        record_index += 1
    return library, error_list


def load_library(filename):
    """Read UTF-8 JSON and reconstruct the library; propagate read and document errors."""
    with open(filename, "r", encoding="utf-8") as file:
        library, error_list = library_from_dict(json.load(file))
    return library, error_list


def save_library(library, filename):
    """Write through a temporary file, replace the destination, and attempt cleanup."""
    dictionary = library_to_dict(library)
    temp_file = filename + ".tmp"
    try:
        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(dictionary, file, indent=4, ensure_ascii=False)
        # Replace the destination only after the temporary file has been closed.
        os.replace(temp_file, filename)
    finally:
        try:
            # Cleanup must not hide the original save error.
            os.remove(temp_file)
        except OSError:
            pass


def book_to_csv_row(book_id, book):
    if book.pages is None:
        pages = ""
    else:
        pages = str(book.pages)
    if book.isbn is None:
        isbn = ""
    else:
        isbn = book.isbn
    if book.rating is None:
        rating = ""
    else:
        rating = rating_from_storage(str(book.rating.quantize(Decimal("0.01"))))
    genres = ""
    for genre in book.genres:
        genres += "- " + genre + "\n" 
    genres = genres[:-1]
    notes = ""
    for note in book.notes:
        text = note["text"].replace("\n", "\n  ")
        notes += "- " + note["date"] + ": " + text + "\n"
    notes = notes[:-1]
    dictionary = {"id" : book_id, 
                  "title" : book.title, 
                  "author" : book.author, 
                  "publisher" : book.publisher, 
                  "status" : book.status, 
                  "pages": pages, 
                  "isbn" : isbn, 
                  "genres" : genres, 
                  "rating" : rating, 
                  "notes" : notes}
    return dictionary


def export_library_csv(library, filename):
    lib = library.list_books()
    temp_file = filename + ".tmp"
    try:
        with open(temp_file, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["id", "title", "author", "publisher", "status", "pages", "isbn", "genres", "rating", "notes"])
            writer.writeheader()
            for book in lib:
                row = book_to_csv_row(book["id"], book["book"])
                writer.writerow(row)
        # Replace the destination only after the temporary file has been closed.
        os.replace(temp_file, filename)
    finally:
        try:
            #Cleanup must not hide the original save error.
            os.remove(temp_file)
        except OSError:
            pass