from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Author(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(100), nullable=False)
  birth_date = db.Column(db.String(20))
  date_of_death = db.Column(db.String(20))

  books = db.relationship('Book', backref='author', cascade="all, delete-orphan")

  def __repr__(self):
    return f'<Author {self.name}>'

  def __str__(self):
    return f"{self.name} (born: {self.birth_date if self.birth_date else 'unknown'}, date of death: {self.date_of_death if self.date_of_death else 'is living'})"


class Book(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  isbn = db.Column(db.String(13), unique=True, nullable=False)
  title = db.Column(db.String(100), unique=True, nullable=False)
  publication_year = db.Column(db.Integer)
  rating = db.Column(db.Integer, default=0)

  author_id = db.Column(db.Integer, db.ForeignKey('author.id'), nullable=False)

  def __repr__(self):
    return f'<Book: {self.title} (ISBN: {self.isbn})>'

  def __str__(self):
    author_name = self.author.name if self.author else "Unknown"
    return f"'{self.title}' by {author_name} (ISBN: {self.isbn}, Year: {self.publication_year if self.publication_year else 'unknown'})"

