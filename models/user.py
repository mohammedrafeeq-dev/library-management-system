"""
User model for the Library Management System.

This module defines the User class which represents a user in the library system.
"""

class User:
    """
    Represents a user in the library system.

    Attributes:
        user_id (int): Unique identifier for the user.
        name (str): Name of the user.
        borrowed_books (list): List of borrowed book IDs.
    """

    def __init__(self, user_id, name):
        """
        Initialize a User instance.

        Args:
            user_id (int): Unique identifier.
            name (str): User name.
        """
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []  # List of book IDs

    def borrow_book(self, book_id):
        """
        Borrow a book.

        Args:
            book_id (int): ID of the book to borrow.
        """
        if book_id not in self.borrowed_books:
            self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        """
        Return a book.

        Args:
            book_id (int): ID of the book to return.

        Returns:
            bool: True if book was borrowed by this user, False otherwise.
        """
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)
            return True
        return False

    def __str__(self):
        """
        String representation of the user.
        """
        return f"ID: {self.user_id}, Name: {self.name}, Borrowed: {len(self.borrowed_books)} books"

    def to_dict(self):
        """
        Convert user to dictionary for database storage.
        """
        return {
            'user_id': self.user_id,
            'name': self.name,
            'borrowed_books': ','.join(map(str, self.borrowed_books))  # Store as comma-separated string
        }