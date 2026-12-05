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

The collection is stored in a JSON file selected at startup.
Changes are saved automatically after successful additions, deletions,
reading status changes, rating changes, and note changes.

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

Books receive incremental internal IDs that are not reused after deletion.
Both existing IDs and the next available ID are preserved in JSON,
so the sequence continues across program restarts.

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

## JSON storage and recovery

At startup, enter the path of a library JSON file. Press Enter to cancel.
If the file does not exist, the application asks whether to create a new,
empty library at that path.

The JSON file stores book IDs, book details, notes with their original dates,
and the next available ID. Ratings are stored as strings with two decimal
places; missing optional values are stored as null.

Unreadable files, malformed JSON, and invalid top-level data prevent startup.
When individual records are invalid, valid records are recovered and the
application reports the position and reason for each rejected record.

To continue after a partial recovery, choose a new destination. Existing
destinations and temporary files are rejected. The original file is preserved.
The recovered collection is saved to the new path before the menu opens,
and subsequent automatic saves use that path.

Saving writes a temporary file beside the destination, then replaces the
destination after the temporary file has been written and closed.

If an automatic save fails, the application reports the failure.
Changes remain available in memory but have not been saved to disk.

## Code organization

- main.py: application entry point
- cli.py: menus, input, output, and confirmations
- book.py: book data and validation
- library.py: collection operations, duplicates, searches, and sorting
- storage.py: JSON conversion, loading, saving, and invalid-record reporting

Book returns defensive copies of genres and notes. Library returns
copies of collection entries, protecting internal IDs while retaining
references to the same Book objects.

## Requirements

Python 3.14 or later. No external packages required.

## Run

From the project folder:

```console
python main.py
```

Enter the library JSON file path when prompted. The selected path is used
for loading and automatic saving during the session.