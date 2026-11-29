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

## Additional Features

### 1. Search by Author
- Case-insensitive author search using SQLAlchemy's `ilike()`.
- Supports partial author name matching.

```http
GET /books/author/Orwell
```

### 2. Year Range Filtering
- Retrieves books published within a specified year range.
- Implements SQLAlchemy's `between()` method.

```http
GET /books/year/1900/2000
```

### 3. Input Validation
- Implements Pydantic field constraints.
- Restricts publication years to 1800–2025.
- Returns HTTP 422 for invalid input.

### 4. Pagination
- Supports dynamic `skip` and `limit` query parameters.
- Implements SQLAlchemy's `offset()` and `limit()` methods.

```http
GET /books/?skip=0&limit=2
```

```bash
python client.py get-books --skip 0 --limit 2
```

### 5. Book Cover Upload
- Supports multipart file uploads using FastAPI.
- Uploads images to AWS S3 using Boto3.
- Generates unique object identifiers using UUID.
- Stores the corresponding S3 URL in the SQLite database.

```http
POST /books/{book_id}/cover
```

```bash
python client.py upload-cover --book-id 1 --file-path cover.jpg
```
