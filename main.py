from fastapi import FastAPI
from db import *
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan = lifespan)

@app.get("/")
def index():
    return {"Hello": "World"}

@app.get("/books")
def all_books():
    books : list[Book] = select_all_books()
    result : list[dict] = []
    for book in books:
        result.append(toJson(book))
    return result

@app.get("/books/{book_id}")
def get_book(book_id: int):
    book : Book | None =  select_book(book_id)
    return {"Error": "No such ID"} if book == None else toJson(book)
    

@app.post("/books/add-book")
def add_book(book : Book):
    new_id = book.id if book.id != None else None
    if new_id != None and get_book(new_id) != None:
        return {"Error": "ID already taken"}
    insert_book(book)
    new_id = book.id
    return get_book(new_id)
