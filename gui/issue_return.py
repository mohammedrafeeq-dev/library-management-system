"""
Issue/Return page for the Library Management System.

Handles issuing and returning books.
"""

import tkinter as tk
from tkinter import ttk, messagebox

class IssueReturn(tk.Frame):
    """
    Issue/Return frame for borrowing and returning books.
    """

    def __init__(self, parent, library):
        """
        Initialize the issue/return page.

        Args:
            parent: Parent widget.
            library: Library instance.
        """
        super().__init__(parent, bg='')
        self.library = library

        self.create_widgets()

    def create_widgets(self):
        """
        Create widgets for the page.
        """
        # Header
        header = ttk.Label(self, text="Issue / Return Books", style='Header.TLabel')
        header.pack(pady=20)

        # Issue frame
        issue_frame = tk.Frame(self, bg='', highlightthickness=1, bd=0)
        issue_frame.pack(pady=10, padx=20, fill='x')

        ttk.Label(issue_frame, text="Issue Book", font=('Arial', 12, 'bold')).pack(pady=5)

        # User ID for issue
        ttk.Label(issue_frame, text="User ID:").pack(anchor='w', padx=5)
        self.issue_user_entry = ttk.Entry(issue_frame, width=30)
        self.issue_user_entry.pack(pady=5)

        # Book ID for issue
        ttk.Label(issue_frame, text="Book ID:").pack(anchor='w', padx=5)
        self.issue_book_entry = ttk.Entry(issue_frame, width=30)
        self.issue_book_entry.pack(pady=5)

        # Issue button
        issue_btn = ttk.Button(issue_frame, text="Issue Book", command=self.issue_book)
        issue_btn.pack(pady=10)

        # Return frame
        return_frame = tk.Frame(self, bg='', highlightthickness=1, bd=0)
        return_frame.pack(pady=20, padx=20, fill='x')

        ttk.Label(return_frame, text="Return Book", font=('Arial', 12, 'bold')).pack(pady=5)

        # User ID for return
        ttk.Label(return_frame, text="User ID:").pack(anchor='w', padx=5)
        self.return_user_entry = ttk.Entry(return_frame, width=30)
        self.return_user_entry.pack(pady=5)

        # Book ID for return
        ttk.Label(return_frame, text="Book ID:").pack(anchor='w', padx=5)
        self.return_book_entry = ttk.Entry(return_frame, width=30)
        self.return_book_entry.pack(pady=5)

        # Return button
        return_btn = ttk.Button(return_frame, text="Return Book", command=self.return_book)
        return_btn.pack(pady=10)

    def issue_book(self):
        """
        Issue a book to a user.
        """
        user_id_str = self.issue_user_entry.get().strip()
        book_id_str = self.issue_book_entry.get().strip()

        if not user_id_str or not book_id_str:
            messagebox.showerror("Error", "User ID and Book ID are required!")
            return

        try:
            user_id = int(user_id_str)
            book_id = int(book_id_str)
        except ValueError:
            messagebox.showerror("Error", "IDs must be integers!")
            return

        if self.library.issue_book(user_id, book_id):
            messagebox.showinfo("Success", "Book issued successfully!")
            self.clear_issue_form()
        else:
            messagebox.showerror("Error", "Failed to issue book. Check if book is available or user exists.")

    def return_book(self):
        """
        Return a book from a user.
        """
        user_id_str = self.return_user_entry.get().strip()
        book_id_str = self.return_book_entry.get().strip()

        if not user_id_str or not book_id_str:
            messagebox.showerror("Error", "User ID and Book ID are required!")
            return

        try:
            user_id = int(user_id_str)
            book_id = int(book_id_str)
        except ValueError:
            messagebox.showerror("Error", "IDs must be integers!")
            return

        if self.library.return_book(user_id, book_id):
            messagebox.showinfo("Success", "Book returned successfully!")
            self.clear_return_form()
        else:
            messagebox.showerror("Error", "Failed to return book. Check if book was borrowed by this user.")

    def clear_issue_form(self):
        """
        Clear the issue form.
        """
        self.issue_user_entry.delete(0, 'end')
        self.issue_book_entry.delete(0, 'end')

    def clear_return_form(self):
        """
        Clear the return form.
        """
        self.return_user_entry.delete(0, 'end')
        self.return_book_entry.delete(0, 'end')