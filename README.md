# FastAPI-Database-Integration

A REST API for managing a personal library using FastAPI and SQLite, with a Typer client for a command-line interaction. 

## Setup
1. Install dependencies 
```bash
pip install -r requirements.txt
```
2. Run the API
```bash
uvicorn main:app --reload
```
3. Access API docs
http://127.0.0.1:8000/docs

4. Run Typer client
```bash
python client.py [command]
```
5. Back up database
```bash
python backup_gcs.py
python backup_s3.py
```

## Endpoints
- POST '/books/': Create a book
- GET '/books/': List all books
- GET '/books/{book_id}': Get a specific book
- PUT '/books/{book_id}': Update a book
- DELETE '/books/{book_id}': Delete a book

## Typer Commands 
- 'python client.py create-book --title "Books Title" --author "Author Name" --year 2020'
- 'python client.py get-books'
- 'python client.py get-book --book-id 1'
- 'python client.py update-book --book-id 1 --title "New Title" --author "New Author" --year 2021'
- 'python client.py delete-book --book-id 1'