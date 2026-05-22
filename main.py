"""Main program for the Library Management System.

This module provides the main menu interface for interacting with
the library management system.
"""

from library_service import LibraryService
from exceptions import (
    BookNotFoundError,
    MemberNotFoundError,
    BookUnavailableError,
    LoanNotFoundError
)


def display_menu():
    """Display the main menu options."""
    print("\n" + "=" * 50)
    print("  LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. View Members")
    print("7. View Loans")
    print("8. Exit")
    print("=" * 50)


def add_book(service):
    """Handle the add book operation.
    
    Args:
        service (LibraryService): The library service instance
    """
    try:
        book_id = input("\nEnter Book ID: ").strip()
        if not book_id:
            print("❌ Book ID cannot be empty.")
            return
        
        title = input("Enter Book Title: ").strip()
        if not title:
            print("❌ Title cannot be empty.")
            return
        
        author = input("Enter Book Author: ").strip()
        if not author:
            print("❌ Author cannot be empty.")
            return
        
        book = service.add_book(book_id, title, author)
        print(f"✅ Book added: {book.title}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def register_member(service):
    """Handle the register member operation.
    
    Args:
        service (LibraryService): The library service instance
    """
    try:
        member_id = input("\nEnter Member ID: ").strip()
        if not member_id:
            print("❌ Member ID cannot be empty.")
            return
        
        name = input("Enter Member Name: ").strip()
        if not name:
            print("❌ Name cannot be empty.")
            return
        
        email = input("Enter Member Email: ").strip()
        if not email:
            print("❌ Email cannot be empty.")
            return
        
        member = service.register_member(member_id, name, email)
        print(f"✅ Member registered: {member.name}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def borrow_book(service):
    """Handle the borrow book operation.
    
    Args:
        service (LibraryService): The library service instance
    """
    try:
        book_id = input("\nEnter Book ID: ").strip()
        if not book_id:
            print("❌ Book ID cannot be empty.")
            return
        
        member_id = input("Enter Member ID: ").strip()
        if not member_id:
            print("❌ Member ID cannot be empty.")
            return
        
        loan = service.borrow_book(book_id, member_id)
        print(f"✅ {loan.member.name} borrowed {loan.book.title}")
    except BookNotFoundError:
        print("❌ Book not found.")
    except MemberNotFoundError:
        print("❌ Member not found.")
    except BookUnavailableError:
        print("❌ Book is already borrowed.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def return_book(service):
    """Handle the return book operation.
    
    Args:
        service (LibraryService): The library service instance
    """
    try:
        loan_id = input("\nEnter Loan ID: ").strip()
        if not loan_id:
            print("❌ Loan ID cannot be empty.")
            return
        
        loan = service.return_book(loan_id)
        print(f"✅ {loan.member.name} returned {loan.book.title}")
    except LoanNotFoundError:
        print("❌ Loan not found.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def view_books(service):
    """Handle the view books operation.
    
    Args:
        service (LibraryService): The library service instance
    """
    books = service.view_books()
    if not books:
        print("\n❌ No books found.")
        return
    
    print("\n📚 Books:")
    for book in books:
        print(f"  {book}")


def view_members(service):
    """Handle the view members operation.
    
    Args:
        service (LibraryService): The library service instance
    """
    members = service.view_members()
    if not members:
        print("\n❌ No members found.")
        return
    
    print("\n👥 Members:")
    for member in members:
        print(f"  {member}")


def view_loans(service):
    """Handle the view loans operation.
    
    Args:
        service (LibraryService): The library service instance
    """
    loans = service.view_loans()
    if not loans:
        print("\n❌ No loans found.")
        return
    
    print("\n📋 Loans:")
    for loan in loans:
        print(f"  {loan}")


def main():
    """Main program loop.
    
    Initializes the library service and runs the menu-driven interface.
    """
    service = LibraryService()
    
    print("\n🏫 Welcome to the Library Management System!")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == "1":
            add_book(service)
        elif choice == "2":
            register_member(service)
        elif choice == "3":
            borrow_book(service)
        elif choice == "4":
            return_book(service)
        elif choice == "5":
            view_books(service)
        elif choice == "6":
            view_members(service)
        elif choice == "7":
            view_loans(service)
        elif choice == "8":
            print("\n👋 Program closed.")
            break
        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()
