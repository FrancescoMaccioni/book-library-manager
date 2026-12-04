# Book Library Manager

A Python learning project for managing a personal book collection.

## Project status

Work in progress. The application provides a command-line interface for:

- Adding books with validated details and ISBN-10/ISBN-13 checksums
- Listing books and displaying their full details
- Removing books after confirmation
- Changing reading status
- Assigning, replacing, and removing personal ratings
- Adding dated notes and removing selected notes after confirmation
- Searching by partial title, partial author, and reading status
- Choosing title, author, or genre sorting

Data and the next available ID are currently held in memory only.

## Book data

Each book has a title, author, and publisher. Optional fields include
page count, ISBN, multiple genres, and a personal rating.

Reading status can be Unread, Reading, or Read. Only read books can
have a rating. When changing a rated book to Unread or Reading, the
CLI asks for confirmation before removing its rating.

Ratings accept whole and half points from 1 to 10. Whole points may
have a trailing + or -, representing an adjustment of 0.15, provided
the final value remains within the allowed range.

Notes contain text and an automatically assigned local date.

## Collection rules

Books receive incremental internal IDs that are not reused after
deletion within the same Library instance.

Duplicate ISBNs are blocked, including equivalent ISBN-10/ISBN-13 forms.
The existing book is displayed.

When at least one book has no ISBN, matching title, author, and publisher
identify possible duplicates. Comparisons ignore case and surrounding
whitespace. The user can add the new book anyway or cancel.

Books with distinct, non-equivalent ISBNs and matching title and author
are shown as possible other editions. This does not require confirmation.

Combined searches use OR logic. Books matching more criteria appear
first, with alphabetical title order within each group. Leaving all
criteria empty returns all books.

Title sorting is alphabetical. Author sorting uses title as a tie-breaker.
Genre sorting uses each book's alphabetically first genre, then title.
Each book appears once, and books without genres appear last.

## Code organization

- main.py: application entry point
- cli.py: menus, input, output, and confirmations
- book.py: book data and validation
- library.py: collection operations, duplicates, searches, and sorting

Book returns defensive copies of genres and notes. Library returns
copies of collection entries, protecting internal IDs while retaining
references to the same Book objects.

## Requirements

Python 3. No external packages required.

## Run

From the project folder:

```console
python main.py
```

The application starts with an empty collection.