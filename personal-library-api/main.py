from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from database import Book, get_db
import boto3
from uuid import uuid4

app = FastAPI (title = "Personal Library API", description = "API for managing a personal library")

class BookModel (BaseModel):
    title: str
    author: str
    year: int = Field (..., ge = 1800, le = 2025)

@app.post ("/books/", response_model = BookModel)
def create_book (book: BookModel, db: Session = Depends (get_db)):
    db_book = Book (title = book.title, author = book.author, year = book.year)
    db.add (db_book)
    db.commit ()
    db.refresh (db_book)
    return db_book

@app.post ("/books/{book_id}/cover")
def upload_cover (book_id: int, file: UploadFile = File (...), db: Session = Depends (get_db)):
    # Retrieve the corresponding book
    book = db.query (Book).filter (Book.id == book_id).first ()
    
    # Verify book exists
    if not book:
        raise HTTPException (status_code = 404, detail = "Book not found. ")

    # key = f"covers/{book_id}/{file.filename}"
    # Prevents repeated uploads from overwriting each other
    key = f"covers/{book_id}/{uuid4 ().hex}"

    s3 = boto3.client ("s3")
    BUCKET = "amzn-s3-fastapi-dashboard-321918867117-us-east-2-an"

    # Upload the image to AWS S3
    s3.upload_fileobj (file.file, BUCKET, key)

    book.cover_url = f"https://{BUCKET}.s3.amazonaws.com/{key}"

    db.commit ()
    db.refresh (book)

    return book
    
@app.get ("/books/")
def get_books (skip: int = 0, limit: int = 10, db: Session = Depends (get_db)):
    return db.query (Book).offset (skip).limit (limit).all ()

@app.get ("/books/{book_id}")
def get_book (book_id: int, db: Session = Depends (get_db)):
    book = db.query (Book).filter (Book.id == book_id).first ()
    if not book:
        raise HTTPException (status_code = 404, detail = "Book not found. ")
    return book

@app.get ("/books/author/{author}")
def get_books_authored (author: str, db: Session = Depends (get_db)):
    ## SQL:
    # SELECT * FROM books WHERE LOWER (author) LIKE LOWER ('%Orwell%');
    authored = db.query (Book).filter (Book.author.ilike (f"%{author}%")).all ()
    if not authored: 
        raise HTTPException (status_code = 404, detail = "No books authored. ")
    return authored

@app.get ("/books/year/{start_year}/{end_year}")
def get_books_in_range (start_year: int, end_year: int, db: Session = Depends (get_db)):
    range = db.query (Book).filter (Book.year.between (start_year, end_year)).all ()
    if not range:
        return HTTPException (status_code = 404, detail = "No books matched the given criteria. ")
    return range

@app.put ("/books/{book_id}", response_model = BookModel)
def update_book (book_id: int, book: BookModel, db: Session = Depends (get_db)):
    db_book = db.query (Book).filter (Book.id == book_id).first ()
    if not db_book:
        raise HTTPException (status_code = 404, detail = "Book not found. ")
    db_book.title = book.title
    db_book.author = book.author
    db_book.year = book.year
    db.commit ()
    return db_book

@app.delete ("/books/{book_id}")
def delete_book (book_id: int, db: Session = Depends (get_db)):
    db_book = db.query (Book).filter (Book.id == book_id).first ()
    if not db_book:
        raise HTTPException (status_code = 404, detail = "Book not found. ")
    db.delete (db_book)
    db.commit ()
    return {"message": "Book deleted"}