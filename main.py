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
    if book.id != None and get_book(book.id) != None:
        return {"Error": "ID already taken"}
    if not book.name or not book.date or not book.author:
        return {"Error": "Incomplete record"}
    insert_book(book)
    return get_book(book.id)
