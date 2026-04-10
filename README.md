# Library Management System

A polished, portfolio-ready desktop application built with Python, Tkinter, and SQLite. This system simulates real-world library workflows with clean architecture, intuitive navigation, and persistent book tracking.

[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.13%2B-blue)](https://www.python.org/)

## ✨ Highlights

- **Full library lifecycle**: add, edit, delete, issue, and return books
- **Search and filter**: find books by title, author, or book ID
- **Data persistence**: SQLite stores all inventory and loan records locally
- **Modern GUI**: responsive sidebar navigation and clean page layout
- **CSV export**: download the book inventory for reporting or sharing
- **Object-oriented design**: modular models, services, and UI components

## 🚀 Features

- Add new books with title, author, genre, and quantity
- Update existing book details in a structured form
- Delete books safely from inventory
- Issue books to users and track borrowing status
- Return overdue books and update availability automatically
- Search and view book records instantly
- Export current inventory to CSV for offline reporting
- Clean separation between UI, business logic, and database layers

## 🧩 Tech Stack

- Python 3.13+
- Tkinter for desktop UI
- SQLite for local database persistence
- Pillow for image and UI asset handling
- CSV module for simple export support

## 📸 Screenshots

![Dashboard](screenshots/dashboard.png)

![Manage Books](screenshots/manage_books.png)

![Issue/Return](screenshots/issue_return.png)

![Search](screenshots/search.png)

## 🛠️ Installation

1. Clone the repository:

```bash
git clone https://github.com/mohammedrafeeq-dev/library-management-system.git
cd library-management-system
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Launch the app:

```bash
python main.py
```

4. (Optional) Seed sample data for quick testing:

```bash
python test.py
```

## 🧭 Project Structure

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

## 💡 Notes

- The application stores data locally in `database/library.db`.
- Replace placeholder screenshots with real captures for a live GitHub portfolio.
- This repo is ready for further enhancements such as user authentication, role management, and reporting dashboards.

## ✅ Want to Improve It Further?

Consider adding:

- user login and admin access control
- overdue fine calculation
- book reservation and waiting list
- enhanced export formats like Excel or PDF

---

Built for portfolio presentation and practical desktop library management.