# 📚 Digital Library Management System

A modern Flask-based web application to manage a personal collection of books and authors.

## Features
- **Full CRUD**: Add, view, and delete books and authors.
- **Advanced Deletion**: Uses SQLAlchemy cascade logic to manage author-book relationships.
- **Search & Sort**: Filter by title/ISBN and sort by various criteria.
- **Modern UI**: Responsive card-based design with CSS animations.
- **Rating System**: 1-10 star rating integration.

## Installation & Setup
1. Clone the repository.
2. Install dependencies: `pip install flask flask-sqlalchemy`.
3. Initialize the database with sample data:
   ```bash
   python3 seed.py
4. Start the server:
   ```bash
   python3 app.py