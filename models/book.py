"""
Book model for the Library Management System.

This module defines the Book class which represents a book in the library.
"""

class Book:
    """
    Represents a book in the library system.

    Attributes:
        book_id (int): Unique identifier for the book.
        title (str): Title of the book.
        author (str): Author of the book.
        quantity (int): Total quantity of the book in the library.
        available_quantity (int): Number of available copies.
        status (str): Status of the book ('available', 'borrowed', etc.).
    """

    def __init__(self, book_id, title, author, quantity):
        """
        Initialize a Book instance.

        Args:
            book_id (int): Unique identifier.
            title (str): Book title.
            author (str): Book author.
            quantity (int): Total quantity.
        """
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity
        self.available_quantity = quantity  # Initially all are available
        self.status = 'available' if quantity > 0 else 'unavailable'

    def update_status(self):
        """
        Update the status based on available quantity.
        """
        if self.available_quantity > 0:
            self.status = 'available'
        else:
            self.status = 'unavailable'

    def borrow_book(self):
        """
        Borrow a copy of the book.

        Returns:
            bool: True if successfully borrowed, False otherwise.
        """
        if self.available_quantity > 0:
            self.available_quantity -= 1
            self.update_status()
            return True
        return False

    def return_book(self):
        """
        Return a copy of the book.

        Returns:
            bool: True if successfully returned, False otherwise.
        """
        if self.available_quantity < self.quantity:
            self.available_quantity += 1
            self.update_status()
            return True
        return False

    def __str__(self):
        """
        String representation of the book.
        """
        return f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Available: {self.available_quantity}/{self.quantity}"

    def to_dict(self):
        """
        Convert book to dictionary for database storage.
        """
        return {
            'book_id': self.book_id,
            'title': self.title,
            'author': self.author,
            'quantity': self.quantity,
            'available_quantity': self.available_quantity,
            'status': self.status
        }