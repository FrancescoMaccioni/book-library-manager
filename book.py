from decimal import Decimal, InvalidOperation
from datetime import date, datetime


ALLOWED_GENRES = {
    "General fiction",
    "Fantasy",
    "Science fiction",
    "Mystery",
    "Thriller",
    "Horror",
    "Romance",
    "Historical fiction",
    "Adventure",
    "Humour",
    "Poetry",
    "Drama",
    "Literary studies",
    "Biography",
    "Autobiography",
    "History",
    "Philosophy",
    "Religion",
    "Psychology",
    "Social sciences",
    "Politics",
    "Science",
    "Mathematics",
    "Computing",
    "Engineering",
    "Medicine",
    "Law",
    "Economics and business",
    "Languages",
    "Reference",
    "Arts",
    "Music",
    "Travel",
    "Food and drink",
    "Sports",
    "Nature and environment",
    "Hobbies",
    "Personal development",
    "Comics and graphic novels",
    "Manga",
    "Children’s books",
    "Young adult",
    "Education",
}


def format_rating(rating):
    whole = int(rating)
    decimal = rating - whole
    if decimal:
        decimal = str(decimal)
        if decimal == "0.5":
            return str(whole) + ".5"
        elif decimal == "0.15":
            return str(whole) + "+"
        elif decimal == "0.85":
            return str(whole + 1) + "-"
    else:
        return str(whole)


class Book:
    def __init__(self, title, author, publisher, pages=None, status="Unread", isbn=None, genres=None, rating=None):
        if not isinstance(title, str):
            raise TypeError("Title must be a string.")
        if not isinstance(author, str):
            raise TypeError("Author must be a string.")
        if not isinstance(publisher, str):
            raise TypeError("Publisher must be a string.")
        title = title.strip()
        author = author.strip()
        publisher = publisher.strip()
        if title == "":
            raise ValueError("Title can't be empty or only a space.")
        if author == "":
            raise ValueError("Author can't be empty or only a space.")
        if publisher == "":
            raise ValueError("Publisher can't be empty or only a space.")
        if pages is not None:
            if not isinstance(pages, int) or isinstance(pages, bool):
                raise TypeError("Number of pages must be an integer number.")
            if pages <= 0:
                raise ValueError("Number of pages must be greater than zero.")  
        if genres is None:
            genres = []
        else:
            if not isinstance(genres, list):
                raise TypeError("Genres must be a list.")
            for genre in genres:
                if not isinstance(genre, str):
                    raise TypeError("Each genre must be a string.")
                if genre not in ALLOWED_GENRES:
                    raise ValueError(f"Invalid genre: {genre!r}.")
            if not (len(genres) == len(set(genres))):
                raise ValueError("Genres must not contain duplicates.")
            
        self._title = title
        self._author = author
        self._publisher = publisher
        self._pages = pages
        self._rating = None
        self.status = status
        self._isbn = self._normalize_and_validate_isbn(isbn)
        self._genres = genres.copy()
        self.rating = rating
        self._notes = []

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @property
    def publisher(self):
        return self._publisher

    @property
    def pages(self):
        return self._pages

    @property
    def status(self):
        return self._status

    @property
    def isbn(self):
        return self._isbn

    @property
    def genres(self):
        return self._genres.copy()

    @property
    def rating(self):
        return self._rating

    @property
    def display_rating(self):
        if self.rating is None:
            return None
        else:
            return format_rating(self.rating)

    @property
    def notes(self):
        copy = []
        for note in self._notes:
            copy.append(note.copy())
        return copy

    @status.setter
    def status(self, new_status):
        if not isinstance(new_status, str):
            raise TypeError("Status must be a string.")
        if not (new_status == "Unread" or new_status == "Reading" or new_status == "Read"):
            raise ValueError("Reading status is not valid.")
        if new_status != "Read" and self._rating is not None:
            raise ValueError("Remove the rating before changing the reading status.")
        self._status = new_status

    @rating.setter
    def rating(self, new_rating):
        if new_rating is not None:
            if self.status != "Read":
                raise ValueError("Only read books can be rated")
            new_rating = self._normalize_and_validate_rating(new_rating)
        self._rating = new_rating

    def _normalize_and_validate_isbn(self, isbn):
        if isbn is not None:
            if not isinstance(isbn, str):
                raise TypeError("ISBN must be a string.")
            isbn = isbn.replace("-", "")
            isbn = isbn.replace(" ", "")
            isbn = isbn.replace("x", "X") 
            isbn = isbn.strip()
            if isbn == "":
                raise ValueError("ISBN can't be empty or only a space.")
            if not (len(isbn) == 10 or len(isbn) == 13):
                raise ValueError("ISBN must contain 10 or 13 characters.")
            check = 0
            if len(isbn) == 10:
                weight = 10
                for char in isbn[:9]:
                    if char not in "0123456789":
                        raise ValueError("ISBN-10 first 9 digits must contain only numbers.")
                    check += int(char) * weight
                    weight -= 1
                if not isbn[-1] == "X" and isbn[-1] not in "0123456789":
                    raise ValueError("ISBN-10 last digit can be X or a number.")
                if isbn[-1] == "X":
                    check += 10
                else:
                    check += int(isbn[-1])
                if check % 11:
                    raise ValueError("ISBN-10 check digit is invalid.")
            else:
                weight = 1
                for char in isbn:
                    if char not in "0123456789":                       
                        raise ValueError("ISBN-13 digits must contain only numbers.")
                    check += int(char) * weight
                    if weight == 1:
                        weight += 2
                    else: 
                        weight -= 2
                if not (isbn[:3] == "978" or isbn[:3] == "979"):
                    raise ValueError("ISBN-13 first 3 digits must be \"978\" or \"979\".")
                if check % 10:
                    raise ValueError("ISBN-13 check digit is invalid.")
        return isbn

    def _normalize_and_validate_rating(self, rating):
        if rating is not None:
            if not isinstance(rating, str):
                raise TypeError("Rating must be a string.")
            rating = rating.strip()
            if rating == "":
                raise ValueError("Rating can't be empty or only a space.")
            plus_minus = None
            if rating[-1] == "+" or rating[-1] == "-":
                plus_minus = rating[-1]
                rating = rating[:-1]
            if "+" in rating or "-" in rating:
                raise ValueError("Invalid rating format.")
            try:
                rating = Decimal(rating)
            except InvalidOperation:
                raise ValueError("Invalid rating format.")
            if not rating.is_finite():
                raise ValueError("Rating must be finite.")
            if rating < 1 or rating > 10:
                raise ValueError("Rating must be between 1 and 10.")
            if (2 * rating) % 1:
                raise ValueError("Rating must use whole or half points.")
            if plus_minus is not None:
                if rating % 1:
                    raise ValueError("Rating modifiers require a whole number.")
                if plus_minus == "+":
                    rating += Decimal("0.15")
                else: 
                    rating -= Decimal("0.15")
                if rating < 1 or rating > 10:
                    raise ValueError("Rating must be between 1 and 10.")
        return rating

    def add_note(self, text):
        if not isinstance(text, str):
            raise TypeError("Note must be a string.")
        text = text.strip()
        if text == "":
            raise ValueError("Note can't be empty or only a space.")
        note_date = date.today().isoformat()
        note = {"date" : note_date, "text" : text}
        self._notes.append(note)

    def remove_note(self, index):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("Index of the note must be an integer number.")
        if index < 0 or index > len(self._notes) - 1:
            raise IndexError("Note index out of range.")
        del self._notes[index]

    def restore_notes(self, notes):
        """Replace notes with validated copies, preserving dates; leave existing notes unchanged on error."""
        restored_notes = []
        if not isinstance(notes, list):
            raise TypeError("Notes must be provided as list.")
        for note in notes:
            if not isinstance(note, dict):
                raise TypeError("Each element-note must be a dictionary.")
            if "date" not in note or "text" not in note:
                raise ValueError("Each dictionary must contain date and text.")
            if not isinstance(note["date"], str) or not isinstance(note["text"], str):
                raise TypeError("Note must be a string.")
            text = note["text"].strip()
            note_date = note["date"]
            if text == "":
                raise ValueError("Note can't be empty or only a space.")
            try:
                formatted_date = datetime.strptime(note_date, "%Y-%m-%d")
                if note_date != formatted_date.date().isoformat():
                    raise ValueError
            except ValueError:
                raise ValueError("Note date must be provided in correct format.")
            note_dict = {"date" : note_date, "text" : text}
            restored_notes.append(note_dict)
        self._notes = restored_notes
            
        
if __name__ == "__main__":
    libro = Book("Signore degli anelli", "Tolkien", "Mondadori")
    print(libro.title, libro.author, libro.publisher)