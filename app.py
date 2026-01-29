import os
from flask import Flask, render_template, request, redirect, url_for, flash
from data_models import db, Author, Book

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ein_sehr_geheimer_und_komplexer_schluessel'
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f'sqlite:///{os.path.join(basedir, "data", "library.sqlite")}'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


@app.route('/book/<int:book_id>')
def book_detail(book_id):
    """Display detailed information about a specific book."""
    book = Book.query.get_or_404(book_id)
    return render_template('book_detail.html', book=book)


@app.route('/author/<int:author_id>/delete', methods=['POST'])
def delete_author(author_id):
    """Delete an author and all their associated books."""
    author = Author.query.get_or_404(author_id)
    name = author.name
    db.session.delete(author)
    db.session.commit()
    flash(f'Author "{name}" and all their books were deleted.', 'success')
    return redirect(url_for('home'))


@app.route('/book/<int:book_id>/delete', methods=['POST'])
def delete_book(book_id):
    """Delete a specific book and its author if no other books remain."""
    book = Book.query.get_or_404(book_id)
    author = book.author
    title = book.title

    try:
        db.session.delete(book)
        db.session.commit()

        if author and len(author.books) == 0:
            db.session.delete(author)
            db.session.commit()
            flash(f'Book "{title}" and Author "{author.name}" deleted.', 'success')
        else:
            flash(f'Book "{title}" successfully deleted.', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting book: {e}', 'error')

    return redirect(url_for('home'))


@app.route('/add_author', methods=['GET', 'POST'])
def add_author():
    """Add a new author to the database."""
    if request.method == 'POST':
        name = request.form.get('name')
        birth_date = request.form.get('birth_date')
        date_of_death = request.form.get('date_of_death')

        existing_author = Author.query.filter_by(name=name).first()
        if existing_author:
            flash(f'Author "{name}" already exists!', 'error')
            return redirect(url_for('add_author'))

        new_author = Author(
            name=name,
            birth_date=birth_date if birth_date else None,
            date_of_death=date_of_death if date_of_death else None
        )

        try:
            db.session.add(new_author)
            db.session.commit()
            flash(f'Author "{name}" successfully added!', 'success')
            return redirect(url_for('add_author'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding author: {e}', 'error')
            return redirect(url_for('add_author'))

    return render_template('add_author.html')


@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    """Add a new book and associate it with an author."""
    authors = Author.query.order_by(Author.name).all()

    if request.method == 'POST':
        isbn = request.form.get('isbn')
        title = request.form.get('title')
        publication_year = request.form.get('publication_year')
        author_id = request.form.get('author_id')
        rating = request.form.get('rating')

        if not author_id:
            flash('Please select an author!', 'error')
            return render_template('add_book.html', authors=authors)

        if Book.query.filter_by(isbn=isbn).first():
            flash(f'Book with ISBN {isbn} already exists.', 'error')
            return render_template('add_book.html', authors=authors)

        try:
            author_id_int = int(author_id)
            new_book = Book(
                isbn=isbn,
                title=title,
                publication_year=publication_year if publication_year else None,
                author_id=author_id_int,
                rating=int(rating) if rating else 0
            )
            db.session.add(new_book)
            db.session.commit()
            flash(f'Book "{title}" successfully added!', 'success')
            return redirect(url_for('add_book'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding book: {e}', 'error')
            return render_template('add_book.html', authors=authors)

    return render_template('add_book.html', authors=authors)


@app.route('/')
def home():
    """Display the library homepage with search and sort functionality."""
    sort_by = request.args.get('sort_by', 'title')
    search_query = request.args.get('search')

    query = Book.query

    if search_query:
        query = query.filter(
            (Book.title.ilike(f'%{search_query}%')) |
            (Book.isbn.ilike(f'%{search_query}%'))
        )

    if sort_by == 'author':
        books = query.join(Author).order_by(Author.name).all()
    elif sort_by == 'year':
        books = query.order_by(Book.publication_year.desc()).all()
    else:
        books = query.order_by(Book.title).all()

    return render_template('home.html', books=books, current_sort=sort_by)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=8080, debug=True)