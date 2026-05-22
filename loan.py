"""Loan model class for the Library Management System."""

from datetime import datetime


class Loan:
    """Represents a loan transaction in the library.
    
    Attributes:
        loan_id (str): Unique identifier for the loan
        book: Reference to the Book object
        member: Reference to the Member object
        borrow_date (datetime): Date when the book was borrowed
        is_active (bool): Whether the loan is currently active
    """
    
    def __init__(self, loan_id, book, member):
        """Initialize a Loan object.
        
        Args:
            loan_id (str): Unique identifier for the loan
            book: Reference to the Book object
            member: Reference to the Member object
        """
        self.loan_id = loan_id
        self.book = book
        self.member = member
        self.borrow_date = datetime.now()
        self.is_active = True
    
    def close_loan(self):
        """Close the loan by marking it as inactive.
        
        This is called when the book is returned.
        """
        self.is_active = False
    
    def __str__(self):
        """Return string representation of the loan.
        
        Returns:
            str: Loan information in readable format
        """
        status = "Active" if self.is_active else "Closed"
        return f"{self.loan_id} - {self.member.name} borrowed {self.book.title} [{status}]"
    
    def __repr__(self):
        """Return detailed string representation.
        
        Returns:
            str: Detailed loan information
        """
        return f"Loan({self.loan_id}, book_id={self.book.book_id}, member_id={self.member.member_id}, is_active={self.is_active})"
