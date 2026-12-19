# Library Management System

A small desktop library app written in Python with Tkinter and SQLite. It keeps books and users in a local database and gives you four screens: a dashboard with counts, a book manager, an issue/return form, and a search page.

This README describes what the code in this repository actually does. Where something is unfinished, it says so.

## What it does

- Add, edit and delete books (title, author, quantity)
- List all books with total and available copies
- Search books by title, author or book ID
- Issue a book to a user and return it
- Export the current book list to `books_export.csv`
- Show library totals on a dashboard (total copies, available copies, borrowed copies)
- Store everything in SQLite at `database/library.db`

## Requirements

- Python 3.9 or newer
- Tkinter (bundled with the standard Python installer on Windows and macOS; on Debian/Ubuntu install `python3-tk`)
- Pillow, for the background image

## Setup and run

```bash
pip install -r requirements.txt
mkdir -p database
python main.py
```

The `database` directory is not in the repository (it is gitignored), and the app does not create it. If you skip the `mkdir`, the first database call fails with `sqlite3.OperationalError: unable to open database file`.

The app also needs `LMS Background.jpg` in the project root. It raises `FileNotFoundError` at startup if the file is missing. That file is in the repository.

## Sample data

The app starts with an empty database, and there is no screen for adding users. To get something to work with:

```bash
python test.py    # adds 4 books and 3 users (IDs 1-4 and 1-3)
python check.py   # prints the books, users and statistics to the terminal
```

Run `test.py` once. Running it twice inserts the same books again under new IDs.

## Project layout

```
main.py               starts the Tkinter app
models/book.py        Book: quantity, available_quantity, borrow/return
models/user.py        User: name and the list of borrowed book IDs
services/database.py  SQLite access: schema, CRUD, search
services/library.py   business logic on top of the database
gui/app.py            main window, sidebar navigation, background image
gui/dashboard.py      counts page
gui/manage_books.py   add/update/delete form, book table, CSV export
gui/issue_return.py   issue and return forms
gui/search.py         search page
assets/styles.py      ttk styles
test.py               sample-data seeder
check.py              prints the database contents
```

## What is finished

- Book CRUD, CSV export and search all work and write through to SQLite.
- Issue and return update the database correctly: `books.available_quantity` goes down and up, and the user's `borrowed_books` list is updated.
- The GUI runs and the four screens switch without errors.

## What is not finished

- **Issue and return are invisible in the interface.** The database row is updated correctly, but `get_all_books()` and `search_books()` rebuild each `Book` from the `quantity` column only, so the table and the dashboard always show every copy as available. After issuing one copy of a book with quantity 5, the database says 4 available while the app still shows 5 and a borrowed count of 0. The fix is to load `available_quantity` and `status` in those two queries, the way `get_book_by_id()` already does.
- **No user management.** Users can only be created by running `test.py`. There is no screen to add, edit or list users, so the issue/return forms depend on knowing user IDs in advance.
- **No login, roles or permissions.** Anyone who runs the app has full access.
- **No due dates, fines or reservations.**
- **No automated tests.** `test.py` seeds data and `check.py` prints it; neither asserts anything.

## Notes

- Data lives in a single local SQLite file. There is no server and no multi-user support.
- The CSV export always writes `books_export.csv` to the current working directory.
