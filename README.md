# Book Library Manager

A Python learning project for managing a personal book collection.

## Motivation

This project started from a practical need: cataloguing my personal book
collection and keeping a searchable digital list.

The application currently provides a command-line interface, JSON
persistence, and CSV import and export. A future, separate backend project
will explore a multi-user book community with shared ratings.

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
- Displaying reading-status counts and the total number of books
- Exporting the collection to CSV
- Importing books from CSV with validation, duplicate checks, and an import summary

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

## CSV export and import

Use menu option 10 to export the collection and option 11 to import books.

CSV files use UTF-8 encoding, commas as separators, and these column names:

```text
id,title,author,publisher,status,pages,isbn,genres,rating,notes
```

Import requires all ten columns, without duplicate or additional column
names. Columns may appear in a different order.

Missing optional values use empty cells. Genres are stored as a multiline
list inside one cell:

```text
- Fantasy
- Adventure
```

Notes include their original dates. Each note starts with a dash, and
continuation lines have two additional leading spaces:

```text
- 2026-12-05: First line of a note.
  Continuation of the same note.
- 2026-12-06: Another note.
```

Ratings use readable values such as 8, 8.5, 8+, and 8-.
CSV quoting preserves commas, quotation marks, and multiline fields.

### Export

Books are exported in alphabetical title order. An empty collection
produces a file containing only the header.

The CLI asks for confirmation before overwriting an existing destination
and rejects paths whose temporary file already exists. Export writes
through a temporary file before replacing the destination.

Export does not modify the collection or trigger a JSON save.

### Import

Import adds books to the current collection. CSV IDs are ignored;
the library assigns new incremental IDs. Original note dates are preserved.

Invalid records are skipped and reported with their record position
and reason. Positions count data records, excluding the header;
a multiline field does not create additional records.

Duplicate ISBNs are always blocked, including equivalent ISBN-10/ISBN-13
forms and duplicates introduced by earlier records in the same import.

For possible duplicates without an ISBN on at least one book, the user
can add or skip the current book, or apply either choice to all remaining
possible duplicates in that import. This preference resets for each import
and never overrides the ISBN duplicate rule.

Possible other editions are displayed without requiring confirmation.

The final summary reports added books, skipped books, and invalid records.
If at least one book was added, the application saves the updated collection
to the active JSON file once, after processing the import.

### Opening CSV files in Excel

Import the file as UTF-8 text with a comma delimiter, and set the ISBN
column to Text before loading it.

Opening the CSV directly may use a different delimiter depending on local
settings. Excel may also display ISBNs in scientific notation or remove
leading zeros. CSV files do not define spreadsheet cell types.

## Code organization

- main.py: application entry point
- cli.py: menus, input, output, and confirmations
- book.py: book data and validation
- library.py: collection operations, duplicates, searches, and sorting
- storage.py: JSON persistence, CSV export and loading, data conversion, and invalid-record reporting

Book returns defensive copies of genres and notes. Library returns
copies of collection entries, protecting internal IDs while retaining
references to the same Book objects.

## Development approach

I developed this project with support from ChatGPT for breaking requirements
into small tasks, discussing implementation choices, reviewing code, and
running targeted checks.

I wrote most of the code myself, with some AI-provided implementations
discussed during development. The aim was to practise Python, understand
the reasoning behind the code, and learn to assess AI assistance critically.

Checks covered individual functions and integrated application flows.
Filesystem operations in the integrated checks were simulated in memory.
A persistent automated test suite and CI are not included yet.

## Technical example: equivalent ISBNs

**Problem:** Comparing ISBN strings directly would allow the same edition
to be added twice when represented by equivalent ISBN-10 and ISBN-13 codes.

**Decision:** Convert ISBN-10 codes to their ISBN-13 equivalents for
comparison, while preserving the original normalized ISBN in each Book.

**Verification:** Adding or importing an equivalent ISBN was rejected.
The collection and next available ID remained unchanged.

**Limit:** ISBN validation checks structure and checksum; it does not
verify whether the code was actually assigned to a published book.

## Current limitations

The application uses a command-line interface. A graphical or web interface
and multi-user features are not implemented.

## Requirements

Python 3.14 or later. No external packages required.

## Run

From the project folder:

```console
python main.py
```

Enter the library JSON file path when prompted. The selected path is used
for loading and automatic saving during the session.