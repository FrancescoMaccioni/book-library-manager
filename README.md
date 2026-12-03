# Book Library Manager

A Python learning project for managing a personal book collection.

## Project status

Work in progress. The Book and Library classes currently support:

- Validated book details and ISBN-10/ISBN-13 checksums
- Multiple optional genres, reading status, personal ratings, and dated notes
- Adding, retrieving, and removing books by an internal incremental ID
- IDs that are not reused after deletion within the same Library instance
- Blocking duplicate ISBNs, including equivalent ISBN-10/ISBN-13 forms
- Finding possible duplicates when at least one book has no ISBN
- Finding possible other editions by title and author
- Case-insensitive partial searches by title and author
- Filtering by reading status
- Combined OR searches, ranked by matching criteria and then by title
- Listing books alphabetically by title, author, or genre
- Copies of collection entries that protect internal IDs while retaining references to the same Book objects

For genre sorting, each book appears once under its alphabetically first
genre. Books without genres appear last.

These features are available through the Python classes. The command-line
interface, user confirmations, and JSON/CSV storage are not implemented yet.
Data and the next available ID are currently held in memory only.

## Requirements

Python 3. No external packages required.

## Run the current demonstration

From the project folder:

    python book.py

This creates a sample book and prints its title, author, and publisher.