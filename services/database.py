"""
Database manager for the Library Management System.

This module handles all database operations using SQLite.
"""

import sqlite3
import os
from models.book import Book
from models.user import User

class DatabaseManager:
    """
    Manages database operations for the library system.
    """

    def __init__(self, db_path='database/library.db'):
        """
        Initialize the database manager.

        Args:
            db_path (str): Path to the SQLite database file.
        """
        self.db_path = db_path
        self.connection = None
        self.create_tables()

    def connect(self):
        """
        Connect to the database.
        """
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row  # Enable column access by name

    def disconnect(self):
        """
        Disconnect from the database.
        """
        if self.connection:
            self.connection.close()

    def create_tables(self):
        """
        Create necessary tables if they don't exist.
        """
        self.connect()
        cursor = self.connection.cursor()

        # Books table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                book_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                available_quantity INTEGER NOT NULL,
                status TEXT NOT NULL
            )
        ''')

        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                borrowed_books TEXT  -- Comma-separated book IDs
            )
        ''')

        self.connection.commit()
        self.disconnect()

    # Book operations
    def add_book(self, book):
        """
        Add a book to the database.

        Args:
            book (Book): Book instance to add.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO books (book_id, title, author, quantity, available_quantity, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (book.book_id, book.title, book.author, book.quantity, book.available_quantity, book.status))
        self.connection.commit()
        self.disconnect()

    def get_all_books(self):
        """
        Get all books from the database.

        Returns:
            list: List of Book instances.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM books')
        rows = cursor.fetchall()
        self.disconnect()
        return [Book(row['book_id'], row['title'], row['author'], row['quantity']) for row in rows]

    def get_book_by_id(self, book_id):
        """
        Get a book by ID.

        Args:
            book_id (int): Book ID.

        Returns:
            Book or None: Book instance if found, None otherwise.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM books WHERE book_id = ?', (book_id,))
        row = cursor.fetchone()
        self.disconnect()
        if row:
            book = Book(row['book_id'], row['title'], row['author'], row['quantity'])
            book.available_quantity = row['available_quantity']
            book.status = row['status']
            return book
        return None

    def update_book(self, book):
        """
        Update a book in the database.

        Args:
            book (Book): Book instance to update.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('''
            UPDATE books SET title = ?, author = ?, quantity = ?, available_quantity = ?, status = ?
            WHERE book_id = ?
        ''', (book.title, book.author, book.quantity, book.available_quantity, book.status, book.book_id))
        self.connection.commit()
        self.disconnect()

    def delete_book(self, book_id):
        """
        Delete a book from the database.

        Args:
            book_id (int): Book ID to delete.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('DELETE FROM books WHERE book_id = ?', (book_id,))
        self.connection.commit()
        self.disconnect()

    def search_books(self, query, search_by='title'):
        """
        Search books by title, author, or ID.

        Args:
            query (str): Search query.
            search_by (str): Search field ('title', 'author', 'id').

        Returns:
            list: List of matching Book instances.
        """
        self.connect()
        cursor = self.connection.cursor()
        if search_by == 'id':
            cursor.execute('SELECT * FROM books WHERE book_id = ?', (int(query),))
        elif search_by == 'author':
            cursor.execute('SELECT * FROM books WHERE author LIKE ?', ('%' + query + '%',))
        else:  # title
            cursor.execute('SELECT * FROM books WHERE title LIKE ?', ('%' + query + '%',))
        rows = cursor.fetchall()
        self.disconnect()
        return [Book(row['book_id'], row['title'], row['author'], row['quantity']) for row in rows]

    # User operations
    def add_user(self, user):
        """
        Add a user to the database.

        Args:
            user (User): User instance to add.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO users (user_id, name, borrowed_books)
            VALUES (?, ?, ?)
        ''', (user.user_id, user.name, ','.join(map(str, user.borrowed_books))))
        self.connection.commit()
        self.disconnect()

    def get_all_users(self):
        """
        Get all users from the database.

        Returns:
            list: List of User instances.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM users')
        rows = cursor.fetchall()
        self.disconnect()
        users = []
        for row in rows:
            user = User(row['user_id'], row['name'])
            user.borrowed_books = [int(bid) for bid in row['borrowed_books'].split(',') if bid]
            users.append(user)
        return users

    def get_user_by_id(self, user_id):
        """
        Get a user by ID.

        Args:
            user_id (int): User ID.

        Returns:
            User or None: User instance if found, None otherwise.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
        row = cursor.fetchone()
        self.disconnect()
        if row:
            user = User(row['user_id'], row['name'])
            user.borrowed_books = [int(bid) for bid in row['borrowed_books'].split(',') if bid]
            return user
        return None

    def update_user(self, user):
        """
        Update a user in the database.

        Args:
            user (User): User instance to update.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('''
            UPDATE users SET name = ?, borrowed_books = ?
            WHERE user_id = ?
        ''', (user.name, ','.join(map(str, user.borrowed_books)), user.user_id))
        self.connection.commit()
        self.disconnect()

    def delete_user(self, user_id):
        """
        Delete a user from the database.

        Args:
            user_id (int): User ID to delete.
        """
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute('DELETE FROM users WHERE user_id = ?', (user_id,))
        self.connection.commit()
        self.disconnect()