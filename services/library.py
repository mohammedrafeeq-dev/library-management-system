"""
Library service for the Library Management System.

This module defines the Library class which manages books and users.
"""

from services.database import DatabaseManager
from models.book import Book
from models.user import User

class Library:
    """
    Manages the library operations including books and users.
    """

    def __init__(self):
        """
        Initialize the library with a database manager.
        """
        self.db = DatabaseManager()

    # Book management
    def add_book(self, title, author, quantity):
        """
        Add a new book to the library.

        Args:
            title (str): Book title.
            author (str): Book author.
            quantity (int): Quantity.

        Returns:
            Book: The created Book instance.
        """
        # Generate book_id (simple increment)
        books = self.db.get_all_books()
        book_id = max([b.book_id for b in books], default=0) + 1
        book = Book(book_id, title, author, quantity)
        self.db.add_book(book)
        return book

    def get_all_books(self):
        """
        Get all books.

        Returns:
            list: List of Book instances.
        """
        return self.db.get_all_books()

    def get_book_by_id(self, book_id):
        """
        Get a book by ID.

        Args:
            book_id (int): Book ID.

        Returns:
            Book or None: Book instance if found.
        """
        return self.db.get_book_by_id(book_id)

    def update_book(self, book_id, title=None, author=None, quantity=None):
        """
        Update a book's details.

        Args:
            book_id (int): Book ID.
            title (str, optional): New title.
            author (str, optional): New author.
            quantity (int, optional): New quantity.
        """
        book = self.db.get_book_by_id(book_id)
        if book:
            if title:
                book.title = title
            if author:
                book.author = author
            if quantity is not None:
                book.quantity = quantity
                # Adjust available if quantity decreased
                if book.available_quantity > quantity:
                    book.available_quantity = quantity
                book.update_status()
            self.db.update_book(book)

    def delete_book(self, book_id):
        """
        Delete a book.

        Args:
            book_id (int): Book ID.
        """
        self.db.delete_book(book_id)

    def search_books(self, query, search_by='title'):
        """
        Search books.

        Args:
            query (str): Search query.
            search_by (str): Search field.

        Returns:
            list: List of matching books.
        """
        return self.db.search_books(query, search_by)

    # User management
    def add_user(self, name):
        """
        Add a new user.

        Args:
            name (str): User name.

        Returns:
            User: The created User instance.
        """
        users = self.db.get_all_users()
        user_id = max([u.user_id for u in users], default=0) + 1
        user = User(user_id, name)
        self.db.add_user(user)
        return user

    def get_all_users(self):
        """
        Get all users.

        Returns:
            list: List of User instances.
        """
        return self.db.get_all_users()

    def get_user_by_id(self, user_id):
        """
        Get a user by ID.

        Args:
            user_id (int): User ID.

        Returns:
            User or None: User instance if found.
        """
        return self.db.get_user_by_id(user_id)

    # Borrowing system
    def issue_book(self, user_id, book_id):
        """
        Issue a book to a user.

        Args:
            user_id (int): User ID.
            book_id (int): Book ID.

        Returns:
            bool: True if successful, False otherwise.
        """
        user = self.db.get_user_by_id(user_id)
        book = self.db.get_book_by_id(book_id)
        if user and book and book.borrow_book():
            user.borrow_book(book_id)
            self.db.update_book(book)
            self.db.update_user(user)
            return True
        return False

    def return_book(self, user_id, book_id):
        """
        Return a book from a user.

        Args:
            user_id (int): User ID.
            book_id (int): Book ID.

        Returns:
            bool: True if successful, False otherwise.
        """
        user = self.db.get_user_by_id(user_id)
        book = self.db.get_book_by_id(book_id)
        if user and book and user.return_book(book_id) and book.return_book():
            self.db.update_book(book)
            self.db.update_user(user)
            return True
        return False

    # Statistics
    def get_statistics(self):
        """
        Get library statistics.

        Returns:
            dict: Statistics dictionary.
        """
        books = self.get_all_books()
        total_books = sum(b.quantity for b in books)
        available_books = sum(b.available_quantity for b in books)
        borrowed_books = total_books - available_books
        return {
            'total_books': total_books,
            'available_books': available_books,
            'borrowed_books': borrowed_books
        }