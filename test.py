"""
Test script to add sample data to the library.
"""

from services.library import Library

def add_sample_data():
    """
    Add sample books and users.
    """
    library = Library()

    # Add sample books
    library.add_book("The Great Gatsby", "F. Scott Fitzgerald", 5)
    library.add_book("To Kill a Mockingbird", "Harper Lee", 3)
    library.add_book("1984", "George Orwell", 4)
    library.add_book("Pride and Prejudice", "Jane Austen", 2)

    # Add sample users
    library.add_user("Alice Johnson")
    library.add_user("Bob Smith")
    library.add_user("Charlie Brown")

    print("Sample data added successfully!")

if __name__ == "__main__":
    add_sample_data()