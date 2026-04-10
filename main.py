"""
Main entry point for the Library Management System.

This script launches the Tkinter GUI application.
"""

import tkinter as tk
from gui.app import App

def main():
    """
    Main function to run the application.
    """
    root = tk.Tk()
    app = App(root)
    root.mainloop()

if __name__ == "__main__":
    main()