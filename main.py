from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Book(BaseModel):
    Name : str
    Date : int
    Author : str

books : dict[int : dict[str, str | int]] = {
    1: {
        "Name": "Romeo and Juliett",
        "Date": 1597,
        "Author": "William Shakespeare"
    },
    2: {
        "Name": "goo goo",
        "Date": 2026,
        "Author": "gaa gaa"
    }
}

@app.get("/")
def index():
    return {"Hello": "World"}

@app.get("/books")
def all_books():
    return books

@app.get("/books/{book_id}")
def get_book(book_id: int):
    return books[book_id]

@app.post("/books/add-book")
def add_book(*, book_id : int | None = None, book : Book):
    if book_id == None:
        for i in range(len(books) + 1):
            if i not in books:
                book_id = i
                break
    if book_id in books:
        return {"Error:" "ID taken"}
    books[book_id] = book
    return books[book_id]