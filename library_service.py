"""LibraryService class for managing library operations."""

from book import Book
from member import Member
from loan import Loan
from exceptions import (
    BookNotFoundError,
    MemberNotFoundError,
    BookUnavailableError,
    LoanNotFoundError
)


class LibraryService:
    """Service class to manage library operations.
    
    Manages books, members, and loans for the library system.
    """
    
    def __init__(self):
        """Initialize the LibraryService.
        
        Creates empty dictionaries for books and members,
        and an empty list for loans.
        """
        self._books = {}          # {book_id: Book}
        self._members = {}        # {member_id: Member}
        self._loans = []          # [Loan, ...]
        self._loan_counter = 0    # Counter for generating loan IDs
    
    # ==================== Book Operations ====================
    
    def add_book(self, book_id, title, author):
        """Add a new book to the library.
        
        Args:
            book_id (str): Unique identifier for the book
            title (str): Title of the book
            author (str): Author of the book
            
        Returns:
            Book: The newly created Book object
        """
        book = Book(book_id, title, author)
        self._books[book_id] = book
        return book
    
    def view_books(self):
        """Get a list of all books in the library.
        
        Returns:
            list: List of all Book objects
        """
        return list(self._books.values())
    
    def get_book(self, book_id):
        """Get a specific book by ID.
        
        Args:
            book_id (str): The ID of the book to retrieve
            
        Returns:
            Book: The Book object
            
        Raises:
            BookNotFoundError: If the book is not found
        """
        book = self._books.get(book_id)
        if book is None:
            raise BookNotFoundError(f"Book not found.")
        return book
    
    # ==================== Member Operations ====================
    
    def register_member(self, member_id, name, email):
        """Register a new member to the library.
        
        Args:
            member_id (str): Unique identifier for the member
            name (str): Name of the member
            email (str): Email address of the member
            
        Returns:
            Member: The newly created Member object
        """
        member = Member(member_id, name, email)
        self._members[member_id] = member
        return member
    
    def view_members(self):
        """Get a list of all members in the library.
        
        Returns:
            list: List of all Member objects
        """
        return list(self._members.values())
    
    def get_member(self, member_id):
        """Get a specific member by ID.
        
        Args:
            member_id (str): The ID of the member to retrieve
            
        Returns:
            Member: The Member object
            
        Raises:
            MemberNotFoundError: If the member is not found
        """
        member = self._members.get(member_id)
        if member is None:
            raise MemberNotFoundError(f"Member not found.")
        return member
    
    # ==================== Loan Operations ====================
    
    def borrow_book(self, book_id, member_id):
        """Process a book borrowing transaction.
        
        Args:
            book_id (str): The ID of the book to borrow
            member_id (str): The ID of the member borrowing the book
            
        Returns:
            Loan: The newly created Loan object
            
        Raises:
            BookNotFoundError: If the book is not found
            MemberNotFoundError: If the member is not found
            BookUnavailableError: If the book is not available
        """
        book = self.get_book(book_id)
        member = self.get_member(member_id)
        
        if not book.available:
            raise BookUnavailableError(f"Book is already borrowed.")
        
        # Update book status
        book.borrow()
        
        # Create and store loan
        self._loan_counter += 1
        loan_id = f"L{self._loan_counter:03d}"
        loan = Loan(loan_id, book, member)
        self._loans.append(loan)
        
        return loan
    
    def return_book(self, loan_id):
        """Process a book return transaction.
        
        Args:
            loan_id (str): The ID of the loan to close
            
        Returns:
            Loan: The closed Loan object
            
        Raises:
            LoanNotFoundError: If the loan is not found
        """
        loan = None
        for l in self._loans:
            if l.loan_id == loan_id:
                loan = l
                break
        
        if loan is None:
            raise LoanNotFoundError(f"Loan not found.")
        
        if not loan.is_active:
            raise LoanNotFoundError(f"Loan is already closed.")
        
        # Update book and loan status
        loan.book.return_book()
        loan.close_loan()
        
        return loan
    
    def view_loans(self):
        """Get a list of all loans.
        
        Returns:
            list: List of all Loan objects
        """
        return list(self._loans)
    
    def get_active_loans(self):
        """Get a list of all active loans.
        
        Returns:
            list: List of active Loan objects
        """
        return [loan for loan in self._loans if loan.is_active]
