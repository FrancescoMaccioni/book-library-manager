from decimal import Decimal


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