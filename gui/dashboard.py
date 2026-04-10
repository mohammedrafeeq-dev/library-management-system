"""
Dashboard page for the Library Management System.

Displays library statistics.
"""

import tkinter as tk
from tkinter import ttk

class Dashboard(tk.Frame):
    """
    Dashboard frame showing library statistics.
    """

    def __init__(self, parent, library):
        super().__init__(parent, bg='')
        """
        Initialize the dashboard.

        Args:
            parent: Parent widget.
            library: Library instance.
        """
        self.library = library
        self.create_widgets()
        self.refresh_stats()

    def create_widgets(self):
        """
        Create dashboard widgets.
        """
        # Header
        header = ttk.Label(self, text="Library Dashboard", style='Header.TLabel')
        header.pack(pady=20)

        # Stats frame
        stats_frame = tk.Frame(self, bg='', highlightthickness=1, bd=0)
        stats_frame.pack(pady=20, padx=20, fill='x')

        # Total books
        self.total_label = ttk.Label(stats_frame, text="Total Books: 0", font=('Arial', 14))
        self.total_label.pack(pady=10)

        # Available books
        self.available_label = ttk.Label(stats_frame, text="Available Books: 0", font=('Arial', 14))
        self.available_label.pack(pady=10)

        # Borrowed books
        self.borrowed_label = ttk.Label(stats_frame, text="Borrowed Books: 0", font=('Arial', 14))
        self.borrowed_label.pack(pady=10)

        # Refresh button
        refresh_btn = ttk.Button(stats_frame, text="Refresh", command=self.refresh_stats)
        refresh_btn.pack(pady=10)

    def refresh_stats(self):
        """
        Refresh and display statistics.
        """
        stats = self.library.get_statistics()
        self.total_label.config(text=f"Total Books: {stats['total_books']}")
        self.available_label.config(text=f"Available Books: {stats['available_books']}")
        self.borrowed_label.config(text=f"Borrowed Books: {stats['borrowed_books']}")