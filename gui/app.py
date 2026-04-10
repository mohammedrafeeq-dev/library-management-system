"""
Main application GUI for the Library Management System.

This module defines the main Tkinter application controller.
"""

import tkinter as tk
from tkinter import ttk

from services.library import Library
from gui.dashboard import Dashboard
from gui.manage_books import ManageBooks
from gui.issue_return import IssueReturn
from gui.search import Search
from assets.styles import configure_styles

class App:
    """
    Main application class.
    """

    def __init__(self, root):
        """
        Initialize the application.

        Args:
            root: Tkinter root window.
        """
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1000x700")

        # Configure styles
        configure_styles()

        # Initialize library
        self.library = Library()

        # Create main container
        self.main_container = ttk.Frame(self.root)
        self.main_container.pack(fill='both', expand=True)

        # Create sidebar
        self.create_sidebar()

        # Create content frame
        self.content_frame = ttk.Frame(self.main_container)
        self.content_frame.pack(side='right', fill='both', expand=True)

        # Initialize pages
        self.pages = {}
        self.create_pages()

        # Show default page
        self.show_page('Dashboard')

    def create_sidebar(self):
        """
        Create the sidebar with navigation buttons.
        """
        sidebar = ttk.Frame(self.main_container, width=200, style='Form.TFrame')
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)

        # Title
        title_label = ttk.Label(sidebar, text="Navigation", style='Header.TLabel')
        title_label.pack(pady=20)

        # Buttons
        buttons = [
            ("Dashboard", "Dashboard"),
            ("Manage Books", "ManageBooks"),
            ("Issue/Return", "IssueReturn"),
            ("Search", "Search")
        ]

        for text, page_name in buttons:
            btn = ttk.Button(sidebar, text=text, style='Sidebar.TButton',
                           command=lambda p=page_name: self.show_page(p))
            btn.pack(fill='x', padx=10, pady=5)

    def create_pages(self):
        """
        Create all page frames.
        """
        self.pages['Dashboard'] = Dashboard(self.content_frame, self.library)
        self.pages['ManageBooks'] = ManageBooks(self.content_frame, self.library)
        self.pages['IssueReturn'] = IssueReturn(self.content_frame, self.library)
        self.pages['Search'] = Search(self.content_frame, self.library)

        for page in self.pages.values():
            page.pack(fill='both', expand=True)

    def show_page(self, page_name):
        """
        Show the specified page.

        Args:
            page_name (str): Name of the page to show.
        """
        for name, page in self.pages.items():
            if name == page_name:
                page.pack(fill='both', expand=True)
            else:
                page.pack_forget()