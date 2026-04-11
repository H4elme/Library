from sqlmodel import Session, SQLModel, Field, create_engine, select

class Book(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    name: str = None
    date : int = None
    author : str = None

def toJson(book : Book):
    return {book.id : {
        "Name": book.name,
        "Date": book.date,
        "Author": book.author
    }}

def init_db():
    SQLModel.metadata.create_all(engine)

def insert_book(book : Book):
    with Session(engine) as session:
        session.add(book)
        session.commit()

        if book.id == None:
            session.refresh(book)

def select_all_books() -> list[Book]:
    with Session(engine) as session:
        statement = select(Book)
        results = session.exec(statement).all()
        return results

def select_book(id : int) -> Book | None:
    with Session(engine) as session:
            statement = select(Book).where(Book.id == id)
            results = session.exec(statement)
            return results.first()


db_name = "books.db"
SQLite_url = f"sqlite:///{db_name}"
engine = create_engine(SQLite_url, echo = True)