"""
Search page for the Library Management System.

Allows searching books by title, author, or ID.
"""

import tkinter as tk
from tkinter import ttk

class Search(tk.Frame):
    """
    Search frame for finding books.
    """

    def __init__(self, parent, library):
        """
        Initialize the search page.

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
        header = ttk.Label(self, text="Search Books", style='Header.TLabel')
        header.pack(pady=20)

        # Search frame
        search_frame = tk.Frame(self, bg='', highlightthickness=1, bd=0)
        search_frame.pack(pady=10, padx=20, fill='x')

        # Search entry
        ttk.Label(search_frame, text="Search Query:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.grid(row=0, column=1, padx=5, pady=5)

        # Search by combo
        ttk.Label(search_frame, text="Search By:").grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.search_by_combo = ttk.Combobox(search_frame, values=['title', 'author', 'id'], state='readonly')
        self.search_by_combo.current(0)  # Default to title
        self.search_by_combo.grid(row=1, column=1, padx=5, pady=5)

        # Search button
        search_btn = ttk.Button(search_frame, text="Search", command=self.perform_search)
        search_btn.grid(row=2, column=0, columnspan=2, pady=10)

        # Results treeview
        tree_frame = tk.Frame(self, bg='', highlightthickness=0)
        tree_frame.pack(pady=20, padx=20, fill='both', expand=True)

        columns = ('ID', 'Title', 'Author', 'Quantity', 'Available', 'Status')
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

    def perform_search(self):
        """
        Perform the search and display results.
        """
        query = self.search_entry.get().strip()
        search_by = self.search_by_combo.get()

        if not query:
            return

        # Clear existing results
        for item in self.tree.get_children():
            self.tree.delete(item)

        results = self.library.search_books(query, search_by)

        for book in results:
            self.tree.insert('', 'end', values=(
                book.book_id, book.title, book.author, book.quantity,
                book.available_quantity, book.status
            ))