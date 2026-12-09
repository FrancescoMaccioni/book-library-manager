from book import ALLOWED_GENRES, Book
from pathlib import Path
import json
import csv
from library import Library
from storage import load_library, save_library, export_library_csv, load_books_csv


def menu (library, lib_path):
    """Run the main menu and dispatch operations on the shared library."""
    open_menu = True
    while open_menu:
        print(
            "\nMenu of the program:\n"
            "1 - List books\n"
            "2 - Book details\n"
            "3 - Add book\n"
            "4 - Remove book\n"
            "5 - Change reading status\n"
            "6 - Change rating\n"
            "7 - Add note\n"
            "8 - Remove note\n"
            "9 - Search books\n"
            "10 - Export library to CSV\n"
            "11 - Import books from CSV\n"
            "12 - Reading summary\n"
            "0 - Exit\n"
            )
        selector = input("Please select an option: ").strip()
        if selector == "1":
            while True:
                print(
                    "\nSorting possibilities:\n"
                    "1 - Sort by title\n"
                    "2 - Sort by author\n"
                    "3 - Sort by genre\n"
                    "0 - Back to menu\n"
                )
                sort = input("Please select an option: ").strip()
                if sort == "1":
                    books = library.list_books()
                    display_books(books)
                    break
                elif sort == "2":
                    books = library.list_books("author")
                    display_books(books)
                    break
                elif sort == "3":
                    books = library.list_books("genre")
                    display_books(books)
                    break
                elif sort == "0":
                    break
                else:
                    print("Please provide a valid option.")
                    continue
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
        elif selector == "3":
            if add_book_from_cli(library):
                save_library_with_feedback(library, lib_path)
        elif selector == "4":
            if remove_book_from_cli(library):
                save_library_with_feedback(library, lib_path)
        elif selector == "5":
            if change_reading_status_from_cli(library):
                save_library_with_feedback(library, lib_path)
        elif selector == "6":
            if change_rating_from_cli(library):
                save_library_with_feedback(library, lib_path)
        elif selector == "7":
            if add_note_from_cli(library):
                save_library_with_feedback(library, lib_path)
        elif selector == "8":
            if remove_note_from_cli(library):
                save_library_with_feedback(library, lib_path)
        elif selector == "9":
            search_books_from_cli(library)
        elif selector == "10":
            export_library_from_cli(library)
        elif selector == "11":
            if import_books_from_cli(library):
                save_library_with_feedback(library, lib_path)
        elif selector == "12":
            display_summary(library)
        elif selector == "0":
            open_menu = False   
        else:
            print("Please provide a valid option.")


def display_books(books):
    """Display collection entries in the supplied order without modifying them."""
    if len(books):
        for book in books:
            print("ID:", book["id"], "| Title:", book["book"].title, "| Author:", book["book"].author, "| Status:", book["book"].status)
    else:
        print("No books recorded.")   


def read_book_id():
    """Read a positive book ID, or return zero to cancel; retry invalid input.""" 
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
    """Display all book details, using readable labels for unspecified values."""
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
    rating = book.display_rating
    if rating is None:
        rating = "Not rated."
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


def read_non_empty_text(prompt):
    """Read text, remove surrounding whitespace, and retry until non-empty."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Please insert a non-empty value.")    


def read_optional_pages():
    """Read a positive page count, or return None for blank input."""
    while True:
        pages = input("Insert number of pages or keep it empty if unknown.").strip()
        if pages:
            try:
                pages = int(pages)
            except ValueError:
                print("Insert a valid number of pages.")
                continue
            if pages <= 0:
                print("Insert a valid number of pages.")
                continue
            break
        else:
            pages = None
            break
    return pages


def read_reading_status():
    """Read an initial reading status, defaulting to Unread for blank input."""
    while True:
        status = input("Insert reading status: Unread, Reading or Read. Enter or empty input will default Unread.").strip()
        if status == "":
            status = "Unread"
            break
        if status not in ["Unread" , "Reading" , "Read"]:
            print("Insert a valid status.")
            continue
        break
    return status


def read_optional_isbn():
    """Read optional ISBN text; leave normalization and validation to Book."""
    isbn = input("Insert book's isbn or keep it empty if unknown.").strip()
    if isbn == "":
        return None
    else:
        return isbn


def read_optional_genres():
    """Convert numbered selections to unique genre names; retry invalid selections."""
    allowed_genres = sorted(ALLOWED_GENRES)
    while True:
        genres = []
        print("Allowed Genres:")
        for i in range(len(allowed_genres)):
            print(i+1, "|", allowed_genres[i])
        genres_index = input(
                            "Select one or more genres by number, separated by commas (e.g. 1, 4, 7).\n"
                            "Press Enter to leave genres unspecified.\n"
                            "Your selection: ")
        if genres_index.strip() == "":
            return genres
        genres_index = genres_index.split(",")
        try:
            for index in genres_index:
                index = int(index.strip())
                if index > len(allowed_genres) or index < 1:
                    raise ValueError
                if allowed_genres[index-1] not in genres:
                    genres.append(allowed_genres[index-1])
                else:
                    raise ValueError
            return genres
        except ValueError:
                print("Insert a valid selection.")
                continue        


def read_optional_rating(status):
    """Read optional rating text for a read book; leave validation to Book."""
    if status != "Read":
        return None
    rating = input("Insert rating, whole or half-point grades from 1 to 10, with +/- suffixes on the whole numbers. Press Enter to leave the book unrated.").strip()
    if rating == "":
        return None
    return rating


def confirm_action(prompt):
    """Read a y/n confirmation, retrying until a valid choice is provided."""
    while True:
        selection = input(prompt).lower().strip()
        if selection == "y":
            return True
        if selection == "n":
            return False
        else:
            print("Insert a valid and non-empty choice.")
            continue


def read_book():
    """Collect book data and create a Book, retrying invalid ISBNs and ratings."""
    title = read_non_empty_text("Insert book's title: ")
    author = read_non_empty_text("Insert book's author: ")
    publisher = read_non_empty_text("Insert book's publisher: ")
    pages = read_optional_pages()
    status = read_reading_status()
    isbn = read_optional_isbn()
    genres = read_optional_genres()
    rating = read_optional_rating(status)
    while True:
        try:
            book = Book(title, author, publisher, pages, status, isbn, genres)
            break
        except TypeError as error:
            print(f"Cannot create book: {error}")
            isbn = read_optional_isbn()
            continue
        except ValueError as error:
            print(f"Cannot create book: {error}")
            isbn = read_optional_isbn()
            continue
    while True:
        try:
            book.rating = rating    
            break
        except TypeError as error:
            print(f"Invalid rating: {error}")
            rating = read_optional_rating(book.status)
            continue
        except ValueError as error:
            print(f"Invalid rating: {error}")
            rating = read_optional_rating(book.status)
            continue      
    return book


def add_book_from_cli(library):
    """Handle duplicate checks and confirmations before adding a new book."""
    new_book = read_book()
    book = library.find_book_by_isbn(new_book.isbn)
    if book is not None:
        print("Book is already present.")
        display_book_details(book["id"], book["book"])
        return False
    else:
        books = library.find_possible_duplicates(new_book)
        editions = library.find_other_editions(new_book)
        if len(books) != 0:
            display_books(books)
            if not confirm_action("Add this book anyway? (y/n):"):
                return False
        if len(editions) != 0:
            print("You have other editions of this book:")
            display_books(editions)               
        book_id = library.add_book(new_book)
        print("Book added with ID:", book_id)
        return True


def remove_book_from_cli(library):
    """Select a book and remove it only after confirmation."""
    if library.book_count == 0:
        print("No books recorded.")
        return False
    else:
        display_books(library.list_books())
        book_id = read_book_id()
        if book_id:
            try:
                book = library.get_book(book_id)
            except KeyError as error:
                print(f"Book not found: {error}")
                return False
            display_book_details(book_id, book)
            if not confirm_action("Remove this book? (y/n):"):
                return False
            else:
                library.remove_book(book_id)
                print("Book removed.")
                return True
    return False    


def change_reading_status_from_cli(library):
    """Change reading status, confirming rating removal when required."""
    if library.book_count == 0:
        print("No books recorded.")
        return False
    else:
        display_books(library.list_books())
        book_id = read_book_id()
        if book_id:
            try:
                book = library.get_book(book_id)
            except KeyError as error:
                print(f"Book not found: {error}")
                return False
            display_book_details(book_id, book)        
            while True:
                status = input("Enter the new status (Unread, Reading, Read), or press Enter to cancel:").strip()
                if status == "":
                    return False
                if status not in ["Unread" , "Reading" , "Read"]:
                    print("Insert a valid status.")
                    continue
                if status == book.status:
                    print("The book already has this reading status.")
                    return False
                if status in ["Reading", "Unread"] and book.rating is not None:
                    if not confirm_action("Changing the status will remove the rating. Continue? (y/n):"):
                        return False
                    # Clear the rating before changing status to satisfy Book's consistency rules.
                    book.rating = None
                break
            book.status = status
            print("Reading status updated.")
            return True
    return False


def change_rating_from_cli(library):
    """Assign, replace, or remove a rating for a read book."""
    if library.book_count == 0:
        print("No books recorded.")
        return False
    else:
        display_books(library.list_books())     
        book_id = read_book_id()
        if book_id:
            try:
                book = library.get_book(book_id)
            except KeyError as error:
                print(f"Book not found: {error}")
                return False
            display_book_details(book_id, book)
            if book.status != "Read":
                print("Only read books can be rated.")
                return False
            while True:
                selection = input("\nMenu of the program:\n"
                                "1 - Assign a rating\n"
                                "2 - Remove a rating\n"
                                "Press Enter to cancel\n").strip()
                if selection == "":
                    break
                elif selection == "1":
                    rating = input("Insert new rating: ")
                    old_rating = book.rating
                    try:
                        book.rating = rating
                    except TypeError as error:
                        print(f"Rating addition failed: {error}")
                        continue
                    except ValueError as error:
                        print(f"Rating addition failed: {error}")
                        continue
                    if old_rating == book.rating:
                        print("The book already has this rating.")
                        return False
                    print("Rating assigned.")
                    return True
                elif selection == "2":
                    if book.rating is None:
                        print("The book has no rating to remove.")
                        return False
                    book.rating = None
                    print("Rating removed.")
                    return True
                else:
                    print("Please provide a valid option!")
    return False


def add_note_from_cli(library):
    """Add a dated note to the selected book; blank input cancels."""
    if library.book_count == 0:
        print("No books recorded.")
        return False
    else:
        display_books(library.list_books())     
        book_id = read_book_id()
        if book_id:
            try:
                book = library.get_book(book_id)
            except KeyError as error:
                print(f"Book not found: {error}")
                return False
            display_book_details(book_id, book)          
            text = input("Enter a note or Enter to cancel.").strip()
            if text == "":
               return False
            else:
               book.add_note(text)
               print("Note added.")
               return True
    return False


def remove_note_from_cli(library):
    """Select a numbered note and remove it only after confirmation."""
    if library.book_count == 0:
        print("No books recorded.")
        return False
    else:
        display_books(library.list_books())     
        book_id = read_book_id()
        if book_id:
            try:
                book = library.get_book(book_id)
            except KeyError as error:
                print(f"Book not found: {error}")
                return False
            if len(book.notes) == 0:
                print("No notes recorded.")
                return False
            else:
                print("Notes:")
                print("0 | Cancel operation")
                for i in range(len(book.notes)):
                    print(i+1,"|", book.notes[i]["date"], ":", book.notes[i]["text"], "\n")
                while True:
                    try:
                        selector = int(input("Select one note to be removed or 0 to cancel.\n").strip())
                    except ValueError:
                        print("Please insert a valid number.")
                        continue
                    if selector < 0  or selector > len(book.notes):
                        print("Please insert a valid number.")
                        continue
                    else:
                        if selector == 0:
                            return False
                        else:
                            print(book.notes[selector - 1]["date"], ":", book.notes[selector - 1]["text"], "\n")
                            if not confirm_action("Remove this note? (y/n):"):
                                return False
                            else:
                                # Convert the displayed note number to a zero-based index.
                                book.remove_note(selector - 1)
                                print("Note removed.")
                                return True
    return False


def search_books_from_cli(library):
    """Collect optional search criteria and display results in Library's ranked order."""
    if library.book_count == 0:
        print("No books recorded.")
    else:
        title = input("Enter part of the title, or press Enter to skip: ").strip()
        if title == "":
            title = None
        author = input("Enter part of the author's name, or press Enter to skip:").strip()
        if author == "":
            author = None
        while True:
            status = input("Enter reading status (Unread, Reading, Read), or press Enter to skip:").strip()
            if status == "":
                status = None
                break 
            if status not in ["Unread", "Reading", "Read"]:
                print("Invalid status. Choose Unread, Reading or Read, or press Enter to skip.")
                continue
            break
        books = library.search_books(title, author, status)
        if len(books) == 0:
            print("No books match your search.")
        else:
            print("Search results:")
            display_books(books)


def read_library_path():
    """Read a file path, or return None when startup is cancelled."""
    lib_path = input("Enter the library JSON file path, or press Enter to cancel: ").strip()
    if lib_path == "":
        return None
    return lib_path


def prepare_library_from_cli():
    """Prepare the library and save path, protecting the original after partial recovery."""
    lib_path = read_library_path()
    if lib_path is None:
        return None
    else:
        try:
            library, error_list = load_library(lib_path)
        except FileNotFoundError:
            print("Library file not found.")
            if not confirm_action("Create a new library at this path? (y/n):"):
                return None
            else:
                if Path(lib_path + ".tmp").exists():
                    print("The temporary file already exists. Cannot create the library.")
                    return None
                else:
                    new_lib = Library()
                    try:
                        save_library(new_lib, lib_path)
                    except OSError:
                        print("Cannot create the library file. Startup cancelled.")
                        return None
                    else:
                        print("New library created.")
                        return new_lib, lib_path
        except json.JSONDecodeError:
            print("Cannot load library: invalid JSON.")
            return None
        except (TypeError, ValueError):
            print("Cannot load library: invalid data structure.")
            return None
        except OSError:
            print("Cannot load library: unable to read the file.")
            return None
        else:
            if len(error_list) == 0:
                return library, lib_path
            else:
                print("Some records could not be loaded.")
                for i in range(len(error_list)):
                    print("Record", error_list[i]["position"], ":", error_list[i]["reason"])
                while True:
                    print("The original file will be preserved. Choose a new JSON file path to continue, or press Enter to cancel.")
                    new_path = read_library_path()
                    if new_path is None:
                        return None
                    else:
                        if Path(new_path).exists():
                            print("The destination already exists. Choose a new file path.")
                            continue
                        if Path(new_path + ".tmp").exists():
                            print("The temporary file already exists. Choose another file path.")
                            continue
                        break
                try:
                    save_library(library, new_path)
                except OSError:
                    print("Cannot save the recovered library. Startup cancelled.")
                    return None
                else:
                    print("Recovered library saved. The original file was preserved.")
                    return library, new_path


def save_library_with_feedback(library, lib_path):
    """Save to the active path and report success or an operating-system error."""
    try:
        save_library(library, lib_path)
    except OSError:
        print("Save failed. Changes are available in memory but have not been saved to disk.")
    else:
        print("Changes saved.")


def export_library_from_cli(library):
    while True:
        path = input("Enter the destination CSV file path, or press Enter to cancel: ").strip()
        if path == "":
            return
        temp = path + ".tmp"
        if Path(path).exists():
            if not confirm_action("The destination already exists. Overwrite it? (y/n):"):
                return
        if Path(temp).exists():
            print("The temporary file already exists. Choose another file path.")
            continue
        try:
            export_library_csv(library, path)
        except OSError as error:
            print(f"Cannot export library: {error}")
            return
        else:
            print("Library exported successfully.")
            return


def import_books_from_cli(library):
    while True:
        path = input("Enter the source CSV file path, or press Enter to cancel:").strip()
        if path == "":
            return False
        try:
            valid_list, error_list = load_books_csv(path)
        except OSError as error:
            print(f"Cannot read the CSV file: {error}")
            return False
        except UnicodeDecodeError:
            print("Cannot import CSV: the file is not valid UTF-8.")
            return False
        except csv.Error as error:
            print(f"Cannot parse the CSV file: {error}")
            return False
        except ValueError as error:
            print(f"Cannot import CSV: {error}")
            return False
        else:
            books_to_import = []
            imported_count = 0
            skipped_count = 0
            print("Valid records:", len(valid_list))
            for error in error_list:
                print("Record", error["position"], ":", error["reason"])
            for valid in valid_list:
                found_book = library.find_book_by_isbn(valid["book"].isbn)
                if found_book:
                    print("Record:", valid["position"], ": ISBN already present. Book skipped.")
                    display_book_details(found_book["id"], found_book["book"])
                    skipped_count += 1
                else:
                    books_to_import.append(valid)
            duplicate_choice = None
            for book in books_to_import:
                found_book = library.find_book_by_isbn(book["book"].isbn)
                if found_book:
                    print("Record", book["position"], ": ISBN already present. Book skipped.")
                    display_book_details(found_book["id"], found_book["book"])
                    skipped_count += 1
                    continue
                correspondences = library.find_possible_duplicates(book["book"])
                if len(correspondences) != 0:
                    print("Record", book["position"], ": possible duplicate.")
                    display_books(correspondences)
                    if duplicate_choice is None:
                        while True:
                            choice = input(
                                "Possible duplicate:\n"
                                "y - Add this book\n"
                                "n - Skip this book\n"
                                "a - Add all possible duplicates in this import\n"
                                "s - Skip all possible duplicates in this import\n"
                                "Your choice: ").strip().lower()
                            if choice not in ["y", "n", "a", "s"]:
                                print("Please select a valid option.")
                                continue
                            break
                        if choice == "a":
                            duplicate_choice = True
                        elif choice == "s":
                            duplicate_choice = False
                        if choice in ["n", "s"]:
                            print("Book skipped.")
                            skipped_count += 1
                            continue
                    elif duplicate_choice is False:
                        print("Book skipped.")
                        skipped_count += 1
                        continue
                editions = library.find_other_editions(book["book"])
                if len(editions) != 0:
                    print("You have other editions of this book:")
                    display_books(editions)
                book_id = library.add_book(book["book"])
                imported_count += 1
                print("Record", book["position"], ": book added with ID", book_id)
            print("Import completed\n"
                  "Books added:", imported_count, "\n"
                  "Books skipped:", skipped_count, "\n"
                  "Invalid records:", len(error_list))
            break
    if imported_count:
        return True
    return False


def display_summary(library):
    summary = library.reading_summary()
    total = summary["Unread"] + summary["Reading"] + summary["Read"]
    print("Unread:", summary["Unread"], "\n"
          "Reading:", summary["Reading"], "\n"
          "Read:", summary["Read"], "\n"
          "Total:", total)