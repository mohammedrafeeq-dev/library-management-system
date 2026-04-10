"""
Manage Books page for the Library Management System.

Allows adding, editing, deleting, and viewing books.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

class ManageBooks(tk.Frame):
    """
    Manage Books frame for CRUD operations on books.
    """

    def __init__(self, parent, library):
        """
        Initialize the manage books page.

        Args:
            parent: Parent widget.
            library: Library instance.
        """
        super().__init__(parent, bg='')
        self.library = library
        self.selected_book = None

        self.create_widgets()
        self.load_books()

    def create_widgets(self):
        """
        Create widgets for the page.
        """
        # Header
        header = ttk.Label(self, text="Manage Books", style='Header.TLabel')
        header.pack(pady=20)

        # Form frame
        form_frame = tk.Frame(self, bg='', highlightthickness=1, bd=0)
        form_frame.pack(pady=10, padx=20, fill='x')

        # Title
        ttk.Label(form_frame, text="Title:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.title_entry = ttk.Entry(form_frame, width=30)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)

        # Author
        ttk.Label(form_frame, text="Author:").grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.author_entry = ttk.Entry(form_frame, width=30)
        self.author_entry.grid(row=1, column=1, padx=5, pady=5)

        # Quantity
        ttk.Label(form_frame, text="Quantity:").grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.quantity_entry = ttk.Entry(form_frame, width=30)
        self.quantity_entry.grid(row=2, column=1, padx=5, pady=5)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg='')
        btn_frame.grid(row=3, column=0, columnspan=2, pady=10)

        self.add_btn = ttk.Button(btn_frame, text="Add Book", command=self.add_book)
        self.add_btn.pack(side='left', padx=5)

        self.update_btn = ttk.Button(btn_frame, text="Update Book", command=self.update_book, state='disabled')
        self.update_btn.pack(side='left', padx=5)

        self.delete_btn = ttk.Button(btn_frame, text="Delete Book", command=self.delete_book, state='disabled')
        self.delete_btn.pack(side='left', padx=5)

        self.clear_btn = ttk.Button(btn_frame, text="Clear", command=self.clear_form)
        self.clear_btn.pack(side='left', padx=5)

        self.export_btn = ttk.Button(btn_frame, text="Export to CSV", command=self.export_to_csv)
        self.export_btn.pack(side='left', padx=5)

        # Treeview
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

        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)

    def load_books(self):
        """
        Load and display all books in the treeview.
        """
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)

        books = self.library.get_all_books()
        for book in books:
            self.tree.insert('', 'end', values=(
                book.book_id, book.title, book.author, book.quantity,
                book.available_quantity, book.status
            ))

    def add_book(self):
        """
        Add a new book.
        """
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        quantity_str = self.quantity_entry.get().strip()

        if not title or not author or not quantity_str:
            messagebox.showerror("Error", "All fields are required!")
            return

        try:
            quantity = int(quantity_str)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a positive integer!")
            return

        self.library.add_book(title, author, quantity)
        self.load_books()
        self.clear_form()
        messagebox.showinfo("Success", "Book added successfully!")

    def update_book(self):
        """
        Update the selected book.
        """
        if not self.selected_book:
            return

        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        quantity_str = self.quantity_entry.get().strip()

        if not title or not author or not quantity_str:
            messagebox.showerror("Error", "All fields are required!")
            return

        try:
            quantity = int(quantity_str)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a positive integer!")
            return

        self.library.update_book(self.selected_book.book_id, title, author, quantity)
        self.load_books()
        self.clear_form()
        messagebox.showinfo("Success", "Book updated successfully!")

    def delete_book(self):
        """
        Delete the selected book.
        """
        if not self.selected_book:
            return

        if messagebox.askyesno("Confirm", f"Delete book '{self.selected_book.title}'?"):
            self.library.delete_book(self.selected_book.book_id)
            self.load_books()
            self.clear_form()
            messagebox.showinfo("Success", "Book deleted successfully!")

    def on_tree_select(self, event):
        """
        Handle treeview selection.
        """
        selected_items = self.tree.selection()
        if selected_items:
            item = self.tree.item(selected_items[0])
            values = item['values']
            book_id = values[0]
            self.selected_book = self.library.get_book_by_id(book_id)

            self.title_entry.delete(0, 'end')
            self.title_entry.insert(0, self.selected_book.title)
            self.author_entry.delete(0, 'end')
            self.author_entry.insert(0, self.selected_book.author)
            self.quantity_entry.delete(0, 'end')
            self.quantity_entry.insert(0, str(self.selected_book.quantity))

            self.update_btn.config(state='normal')
            self.delete_btn.config(state='normal')
        else:
            self.selected_book = None
            self.update_btn.config(state='disabled')
            self.delete_btn.config(state='disabled')

    def clear_form(self):
        """
        Clear the form fields.
        """
        self.title_entry.delete(0, 'end')
        self.author_entry.delete(0, 'end')
        self.quantity_entry.delete(0, 'end')
        self.selected_book = None
        self.update_btn.config(state='disabled')
        self.delete_btn.config(state='disabled')

    def export_to_csv(self):
        """
        Export books to CSV file.
        """
        books = self.library.get_all_books()

        if not books:
            messagebox.showinfo("Info", "No books to export!")
            return

        filename = "books_export.csv"
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['ID', 'Title', 'Author', 'Quantity', 'Available', 'Status'])
                for book in books:
                    writer.writerow([book.book_id, book.title, book.author, book.quantity, book.available_quantity, book.status])
            messagebox.showinfo("Success", f"Books exported to {filename}!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")