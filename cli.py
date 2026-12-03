def menu (library):
    open_menu = True
    while open_menu:
        print(
            "\nMenu of the program:\n"
            "1 - List books\n"
            "0 - Exit\n"
            )
        selector = input("Please select an option: ").strip()
        if selector == "1":
            books = library.list_books()
            display_books(books)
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