# Book class
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def book_info(self):
        return f"'{self.title}' by {self.author}."
    
    def read(self):
        return f"You should read '{self.title}'."


# Ebooks
from book import Book
class EBook(Book):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)
        self.file_size = file_size  # in MB

    def download(self):
        return f"Downloading '{self.title}' ({self.file_size}MB)..."

    def book_info(self):
        return f"E-Book: '{self.title}' by {self.author}, {self.file_size}MB file."


# AudioBooks
from book import Book
class AudioBook(Book):
    def __init__(self, title, author, duration):
        super().__init__(title, author)
        self.duration = duration  # in hours

    def book_info(self):
        return f"Audio Book: '{self.title}' by {self.author}, {self.duration} hours."

# How it works
if __name__ == "__main__":
    # Create a normal Book
    book1 = Book("Half of a Yellow Sun", "Chimamanda Adichie")
    print(book1.book_info())
    print(book1.read())

    # Create an EBook
    ebook1 = EBook("The Seven Husbands of Evelyn Hugo", "Taylor Jenkins", 12)
    print(ebook1.book_info())
    print(ebook1.download())

    # Create an AudioBook
    audio1 = AudioBook("The Concubine", "Elechi Amadi", 25)
    print(audio1.book_info())
    print(audio1.read())
