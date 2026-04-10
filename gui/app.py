"""
Main application GUI for the Library Management System.

This module defines the main Tkinter application controller.
"""

import os
import tkinter as tk
from tkinter import ttk

from PIL import Image, ImageTk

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
        self.root.resizable(True, True)

        # Configure styles
        configure_styles()

        # Load background image
        background_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'LMS Background.jpg')
        if not os.path.exists(background_path):
            raise FileNotFoundError(f"Background image not found: {background_path}")

        self.image = Image.open(background_path)
        self.bg_image = ImageTk.PhotoImage(self.image.resize((1000, 700), Image.LANCZOS))

        # Create background label
        self.background_label = tk.Label(self.root, image=self.bg_image)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
        self.background_label.lower()

        # Create sidebar frame over the background
        self.sidebar = tk.Frame(self.background_label, bg='', highlightthickness=0, bd=0)
        self.sidebar.place(x=10, y=10, width=220, height=680)

        # Create content frame over the background
        self.content_frame = tk.Frame(self.background_label, bg='', highlightthickness=0, bd=0)
        self.content_frame.place(x=240, y=10, width=740, height=680)

        # Create sidebar widgets
        self.create_sidebar()

        # Initialize library
        self.library = Library()

        # Initialize pages
        self.pages = {}
        self.current_page = None
        self.create_pages()

        # Show default page
        self.show_page('Dashboard')

        # Bind resize event
        self.root.bind('<Configure>', self.on_resize)

    def create_sidebar(self):
        """
        Create the sidebar with navigation buttons.
        """
        # Title
        title_label = ttk.Label(self.sidebar, text="Navigation", style='Header.TLabel')
        title_label.pack(pady=20)

        # Buttons
        buttons = [
            ("Dashboard", "Dashboard"),
            ("Manage Books", "ManageBooks"),
            ("Issue/Return", "IssueReturn"),
            ("Search", "Search")
        ]

        for text, page_name in buttons:
            btn = ttk.Button(self.sidebar, text=text, style='Sidebar.TButton',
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
            page.place_forget()

    def show_page(self, page_name):
        """
        Show the specified page.

        Args:
            page_name (str): Name of the page to show.
        """
        if self.current_page is not None:
            self.current_page.place_forget()

        page = self.pages.get(page_name)
        if page is not None:
            page.place(x=0, y=0, relwidth=1, relheight=1)
            self.current_page = page

    def on_resize(self, event):
        """
        Handle window resize to adjust background and frames.
        """
        if event.widget != self.root:
            return

        new_width = max(event.width, 800)
        new_height = max(event.height, 600)

        # Resize and update the background image
        resized_image = self.image.resize((new_width, new_height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized_image)
        self.background_label.config(image=self.bg_image)
        self.background_label.image = self.bg_image

        # Reposition frames over the background
        self.sidebar.place(x=10, y=10, width=220, height=new_height-20)
        self.content_frame.place(x=240, y=10, width=new_width-250, height=new_height-20)
