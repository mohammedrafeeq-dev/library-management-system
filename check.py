"""
Check script to view data in the library.
"""

from services.library import Library

def check_data():
    """
    Check and print library data.
    """
    library = Library()

    print("Books:")
    books = library.get_all_books()
    for book in books:
        print(book)

    print("\nUsers:")
    users = library.get_all_users()
    for user in users:
        print(user)

    print("\nStatistics:")
    stats = library.get_statistics()
    print(stats)

if __name__ == "__main__":
    check_data()