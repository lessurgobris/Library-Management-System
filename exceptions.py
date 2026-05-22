"""Custom exceptions for the Library Management System."""


class LibraryException(Exception):
    """Base exception class for library-related errors."""
    pass


class BookNotFoundError(LibraryException):
    """Raised when a book with the specified ID is not found."""
    pass


class MemberNotFoundError(LibraryException):
    """Raised when a member with the specified ID is not found."""
    pass


class BookUnavailableError(LibraryException):
    """Raised when a book is not available for borrowing."""
    pass


class LoanNotFoundError(LibraryException):
    """Raised when a loan with the specified ID is not found."""
    pass
