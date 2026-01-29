from app import app
from data_models import db, Author, Book

def seed_data():
    with app.app_context():
        print("🔄 Lösche alte Daten und erstelle Tabellen neu...")
        db.drop_all()
        db.create_all()

        # 1. Autoren erstellen (ca. 20)
        authors = {
            "goethe": Author(name="Johann Wolfgang von Goethe", birth_date="1749-08-28", date_of_death="1832-03-22"),
            "kafka": Author(name="Franz Kafka", birth_date="1883-07-03", date_of_death="1924-06-03"),
            "christie": Author(name="Agatha Christie", birth_date="1890-09-15", date_of_death="1976-01-12"),
            "orwell": Author(name="George Orwell", birth_date="1903-06-25", date_of_death="1950-01-21"),
            "tolkien": Author(name="J.R.R. Tolkien", birth_date="1892-01-03", date_of_death="1973-09-02"),
            "rowling": Author(name="J.K. Rowling", birth_date="1965-07-31"),
            "king": Author(name="Stephen King", birth_date="1947-09-21"),
            "fitzgerald": Author(name="F. Scott Fitzgerald", birth_date="1896-09-24", date_of_death="1940-12-21"),
            "hemingway": Author(name="Ernest Hemingway", birth_date="1899-07-21", date_of_death="1961-07-02"),
            "austen": Author(name="Jane Austen", birth_date="1775-12-16", date_of_death="1817-07-18"),
            "doyle": Author(name="Arthur Conan Doyle", birth_date="1859-05-22", date_of_death="1930-07-07"),
            "atwood": Author(name="Margaret Atwood", birth_date="1939-11-18"),
            "murakami": Author(name="Haruki Murakami", birth_date="1949-01-12"),
            "reid": Author(name="Taylor Jenkins Reid", birth_date="1983-12-20"),
            "hoover": Author(name="Colleen Hoover", birth_date="1979-12-11"),
            "owens": Author(name="Delia Owens", birth_date="1949-04-04"),
            "dostoevsky": Author(name="Fyodor Dostoevsky", birth_date="1821-11-11", date_of_death="1881-02-09"),
            "camus": Author(name="Albert Camus", birth_date="1913-11-07", date_of_death="1960-01-04"),
            "huxley": Author(name="Aldous Huxley", birth_date="1894-07-26", date_of_death="1963-11-22"),
            "remarque": Author(name="Erich Maria Remarque", birth_date="1898-06-22", date_of_death="1870-09-25")
        }

        db.session.add_all(authors.values())
        db.session.commit()

        # 2. Bücher erstellen (ca. 35)
        books = [
            # Klassiker
            Book(isbn="9783150000014", title="Faust: Eine Tragödie", publication_year=1808, rating=10, author_id=authors["goethe"].id),
            Book(isbn="9783150096239", title="Die Verwandlung", publication_year=1915, rating=9, author_id=authors["kafka"].id),
            Book(isbn="9783596168835", title="Mord im Orient-Express", publication_year=1934, rating=8, author_id=authors["christie"].id),
            Book(isbn="9783453142961", title="Altes Leid", publication_year=1920, rating=7, author_id=authors["christie"].id),
            Book(isbn="9783548234106", title="1984", publication_year=1949, rating=10, author_id=authors["orwell"].id),
            Book(isbn="9783423130127", title="Farm der Tiere", publication_year=1945, rating=9, author_id=authors["orwell"].id),
            Book(isbn="9783125738126", title="The Great Gatsby", publication_year=1925, rating=9, author_id=authors["fitzgerald"].id),
            Book(isbn="9783499226014", title="Der alte Mann und das Meer", publication_year=1952, rating=8, author_id=authors["hemingway"].id),
            Book(isbn="9783423141635", title="Stolz und Vorurteil", publication_year=1813, rating=10, author_id=authors["austen"].id),
            Book(isbn="9783423122467", title="Im Westen nichts Neues", publication_year=1929, rating=10, author_id=authors["remarque"].id),
            Book(isbn="9783596203000", title="Der Fremde", publication_year=1942, rating=9, author_id=authors["camus"].id),
            Book(isbn="9783423139564", title="Schuld und Sühne", publication_year=1866, rating=10, author_id=authors["dostoevsky"].id),
            Book(isbn="9783596214563", title="Schöne neue Welt", publication_year=1932, rating=9, author_id=authors["huxley"].id),
            
            # Fantasy & Mystery
            Book(isbn="9783608938289", title="Der Herr der Ringe: Die Gefährten", publication_year=1954, rating=10, author_id=authors["tolkien"].id),
            Book(isbn="9783608938159", title="Der Hobbit", publication_year=1937, rating=9, author_id=authors["tolkien"].id),
            Book(isbn="9783551551672", title="Harry Potter und der Stein der Weisen", publication_year=1997, rating=10, author_id=authors["rowling"].id),
            Book(isbn="9783551551689", title="Harry Potter und die Kammer des Schreckens", publication_year=1998, rating=9, author_id=authors["rowling"].id),
            Book(isbn="9783453435773", title="Es (IT)", publication_year=1986, rating=9, author_id=authors["king"].id),
            Book(isbn="9783453270497", title="The Shining", publication_year=1977, rating=8, author_id=authors["king"].id),
            Book(isbn="9783453049321", title="Sherlock Holmes: Eine Studie in Scharlachrot", publication_year=1887, rating=8, author_id=authors["doyle"].id),
            
            # Moderne Trends & Bestseller
            Book(isbn="9783426281536", title="Der Report der Magd", publication_year=1985, rating=9, author_id=authors["atwood"].id),
            Book(isbn="9783442745937", title="Naokos Lächeln", publication_year=1987, rating=8, author_id=authors["murakami"].id),
            Book(isbn="9783548066738", title="Die sieben Männer der Evelyn Hugo", publication_year=2017, rating=9, author_id=authors["reid"].id),
            Book(isbn="9783423282246", title="Daisy Jones & The Six", publication_year=2019, rating=8, author_id=authors["reid"].id),
            Book(isbn="9783423230124", title="It Ends with Us", publication_year=2016, rating=7, author_id=authors["hoover"].id),
            Book(isbn="9783423262323", title="Verity", publication_year=2018, rating=9, author_id=authors["hoover"].id),
            Book(isbn="9783442718405", title="Der Gesang der Flusskrebse", publication_year=2018, rating=9, author_id=authors["owens"].id)
        ]

        db.session.add_all(books)
        db.session.commit()
        print(f"✅ Datenbank erfolgreich befüllt: {len(authors)} Autoren und {len(books)} Bücher hinzugefügt!")

if __name__ == "__main__":
    seed_data()