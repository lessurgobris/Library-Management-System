"""Book model class for the Library Management System."""


class Book:
    """Represents a book in the library.
    
    Attributes:
        book_id (str): Unique identifier for the book
        title (str): Title of the book
        author (str): Author of the book
        available (bool): Whether the book is available for borrowing
    """
    
    def __init__(self, book_id, title, author):
        """Initialize a Book object.
        
        Args:
            book_id (str): Unique identifier for the book
            title (str): Title of the book
            author (str): Author of the book
        """
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True
    
    def borrow(self):
        """Mark the book as borrowed.
        
        Sets available to False when the book is borrowed.
        """
        self.available = False
    
    def return_book(self):
        """Mark the book as returned.
        
        Sets available to True when the book is returned.
        """
        self.available = True
    
    def __str__(self):
        """Return string representation of the book.
        
        Returns:
            str: Book information in readable format
        """
        status = "Available" if self.available else "Borrowed"
        return f"{self.book_id} - {self.title} by {self.author} [{status}]"
    
    def __repr__(self):
        """Return detailed string representation.
        
        Returns:
            str: Detailed book information
        """
        return f"Book({self.book_id}, '{self.title}', '{self.author}', available={self.available})"
