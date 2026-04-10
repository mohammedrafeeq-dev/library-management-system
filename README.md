# Library Management System (OOP + Tkinter GUI)

A portfolio-ready desktop application that manages library operations with clean architecture, object-oriented design, and a polished Tkinter GUI.

## Features

- Admin-driven library management
- Add, update, and delete books
- Search books by title, author, or ID
- Issue and return books with availability validation
- User borrowing tracking
- Data persistence using SQLite
- Export book data to CSV
- Modern sidebar navigation interface

## Tech Stack

- Python 3.13+
- Tkinter for desktop GUI
- SQLite for local data persistence
- Pillow for image handling
- CSV module for export functionality

## Screenshots

![Dashboard](screenshots/dashboard.png)

![Manage Books](screenshots/manage_books.png)

![Issue/Return](screenshots/issue_return.png)

![Search](screenshots/search.png)

## How to Run

1. Ensure Python 3.7+ is installed on your system.
2. Open a terminal inside the project directory.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
python main.py
```

5. Optionally add sample data for testing:

```bash
python test.py
```

## Project Structure

```
Library Management System/
├── main.py
├── models/
│   ├── book.py
│   └── user.py
├── services/
│   ├── database.py
│   └── library.py
├── gui/
│   ├── app.py
│   ├── dashboard.py
│   ├── manage_books.py
│   ├── issue_return.py
│   └── search.py
├── assets/
│   └── styles.py
├── database/
│   └── library.db
├── screenshots/
│   ├── dashboard.png
│   ├── manage_books.png
│   ├── issue_return.png
│   └── search.png
├── requirements.txt
├── .gitignore
└── README.md
```

## Notes

- The app is designed for desktop use and keeps data locally in `database/library.db`.
- Add actual screenshot images to the `screenshots/` folder for a production GitHub repository.
- If you want to upload to GitHub, add a remote and push the repository.
