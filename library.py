class Library:
    def __init__(self):
        self._books = []

    @property 
    def book_count(self):
        return len(self._books)
    