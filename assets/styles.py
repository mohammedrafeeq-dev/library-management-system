"""
Styles for the Library Management System GUI.

This module configures ttk styles for a modern UI.
"""

import tkinter as tk
from tkinter import ttk

def configure_styles():
    """
    Configure ttk styles for the application.
    """
    style = ttk.Style()

    # Configure general styles
    style.configure('TFrame', background='#f0f0f0')
    style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
    style.configure('TButton', font=('Arial', 10), padding=5)
    style.configure('TEntry', font=('Arial', 10), padding=5)
    style.configure('TCombobox', font=('Arial', 10), padding=5)

    # Sidebar button style
    style.configure('Sidebar.TButton', font=('Arial', 12, 'bold'), padding=10, background='#4a90e2', foreground='white')
    style.map('Sidebar.TButton',
              background=[('active', '#357abd')])

    # Header label
    style.configure('Header.TLabel', font=('Arial', 16, 'bold'), foreground='#333')

    # Treeview style
    style.configure('Treeview', font=('Arial', 10), rowheight=25)
    style.configure('Treeview.Heading', font=('Arial', 10, 'bold'), background='#e0e0e0')

    # Form frame
    style.configure('Form.TFrame', background='#ffffff', relief='raised', borderwidth=1)

    # Status label
    style.configure('Status.TLabel', font=('Arial', 9), foreground='#666')