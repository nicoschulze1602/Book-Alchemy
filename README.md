# 📚 Book Alchemy – Digital Library Management System

Book Alchemy is a Flask-based web application for managing books and authors.
The project focuses on **backend fundamentals**, relational data modeling and clean CRUD operations.

---

## 🚀 Features

### 🗄️ Backend & Data Modeling
- Full CRUD operations for books and authors
- Relational data modeling using SQLAlchemy
- Cascade delete logic to maintain data integrity between authors and books

### 🔍 Querying & Filtering
- Search books by title or ISBN
- Sort books by different criteria

### ⭐ Additional Functionality
- Rating system (1–10 stars) for books

### 🎨 UI (Secondary Focus)
- Responsive card-based layout
- Basic CSS animations for improved UX

---

## 🧱 Tech Stack

- **Python**
- **Flask**
- **SQLAlchemy**
- **SQLite** (local development)
- HTML & CSS

---

## 🏗️ Architecture & Structure

- Flask routes handle HTTP requests
- SQLAlchemy models represent domain entities
- Clear separation between application logic and persistence
- Emphasis on maintainable CRUD logic and database relations

---

## ⚙️ Local Setup

```bash
git clone https://github.com/your-username/book-alchemy.git
cd book-alchemy
pip install flask flask-sqlalchemy
python seed.py
python app.py
