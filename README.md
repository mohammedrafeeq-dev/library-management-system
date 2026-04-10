# Library Management System

A professional desktop application for managing a library system built with Python, OOP principles, and Tkinter GUI.

## Features

- **User Roles**: Admin access for managing the library
- **Book Management**: Add, update, delete, and view books
- **Borrowing System**: Issue and return books with availability tracking
- **Search Functionality**: Search books by title, author, or ID
- **Data Persistence**: SQLite database for reliable data storage
- **Modern UI**: Clean Tkinter interface with sidebar navigation
- **Export to CSV**: Export book data to CSV file

## Project Structure

```
library_system/
│
├── main.py                 # Application entry point
├── models/
│   ├── book.py            # Book model class
│   ├── user.py            # User model class
│
├── services/
│   ├── library.py         # Library business logic
│   ├── database.py        # Database operations
│
├── gui/
│   ├── app.py             # Main GUI controller
│   ├── dashboard.py       # Dashboard page
│   ├── manage_books.py    # Book management page
│   ├── issue_return.py    # Issue/return page
│   ├── search.py          # Search page
│
├── assets/
│   └── styles.py          # UI styling
│
├── database/
│   └── library.db         # SQLite database
│
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## Installation & Setup

1. Ensure Python 3.7+ is installed
2. Clone or download the project
3. Install dependencies (tkinter is built-in, no external deps needed)
4. Run the application:

```bash
python main.py
```

## Usage

1. **Dashboard**: View library statistics (total, available, borrowed books)
2. **Manage Books**: Add new books, edit existing ones, delete books, export to CSV
3. **Issue/Return**: Borrow books for users or return borrowed books
4. **Search**: Find books by title, author, or ID

## Sample Data

Run `python test.py` to add sample books and users for testing.

## OOP Design

- **Book**: Represents a book with ID, title, author, quantity, availability
- **User**: Represents a library user with borrowed books tracking
- **Library**: Manages books and users, handles business logic
- **DatabaseManager**: Handles all SQLite database operations
- **App**: Main GUI controller with page navigation

## Technologies Used

- Python 3
- Tkinter (built-in GUI)
- SQLite3 (built-in database)
- CSV module (for export)

## Code Quality

- Object-oriented design with encapsulation
- Separation of concerns (models, services, GUI)
- Input validation and error handling
- Docstrings for documentation
- Clean, readable code structure