def menu (library):
    open_menu = True
    while open_menu:
        print(
            "\nMenu of the program:\n"
            "1 - List books\n"
            "2 - Book details\n"
            "0 - Exit\n"
            )
        selector = input("Please select an option: ").strip()
        if selector == "1":
            books = library.list_books()
            display_books(books)
        elif selector == "2":
            book_id = read_book_id()
            if not book_id:
                continue
            try:
                book = library.get_book(book_id)
            except KeyError:
                print("Book not found.")
                continue
            display_book_details(book_id, book)
        elif selector == "0":
            open_menu = False   
        else:
            print("Please provide a valid option!")


def display_books(books):
    if len(books):
        for book in books:
            print("ID:", book["id"], "| Title:", book["book"].title, "| Author:", book["book"].author, "| Status:", book["book"].status)
    else:
        print("No books recorded.")   


def read_book_id(): 
    while True:
        print("0 | Back to menu")
        try:
            book_id = int(input("Insert book ID: "))
        except ValueError:
            print("ID must be a number.\n")
            continue
        if book_id < 0:
            print("ID must be a positive number.\n")
            continue  
        return book_id      


def display_book_details(book_id, book):
    title = book.title
    author = book.author
    publisher = book.publisher
    status = book.status
    pages = book.pages
    if pages is None:
        pages = "Unknown"
    isbn = book.isbn
    if isbn is None:
        isbn = "Unknown"
    genres = ", ".join(book.genres)
    if genres == "":
        genres = "Undefined"
    rating = book.rating
    if rating is None:
        rating = "Not rated"
    notes = book.notes
    print("ID:", book_id, 
          "\nTitle:", title,
          "\nAuthor:", author,
          "\nPublisher:", publisher,
          "\nStatus:", status,
          "\nPages:", pages,
          "\nISBN:", isbn,
          "\nGenres:", genres,
          "\nRating:", rating,)
    if len(notes) == 0:
        print("Notes: No notes recorded.")
    else:
        print("Notes:", notes[0]["date"], ":", notes[0]["text"], "\n")
        if len(notes) > 1:
            for note in notes[1:]:
                print("      ", note["date"], ":", note["text"], "\n")