# FastAPI Book Database Example

This is a simple RESTful API for managing a book database using FastAPI and SQLite (with SQLAlchemy ORM).

## Features

- Create, read, update, and delete books
- RESTful architecture
- SQLite database for persistence
- Easy to expand

## Getting Started

1. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

2. **Run the server**
    ```bash
    uvicorn app.main:app --reload
    ```

3. **API Documentation**

    Go to [http://localhost:8000/docs](http://localhost:8000/docs) in your browser for interactive Swagger docs.

## Project Structure

```
app/
  main.py        # FastAPI app and endpoints
  models.py      # SQLAlchemy models
  schemas.py     # Pydantic schemas
  crud.py        # CRUD operations
  database.py    # Database connection
requirements.txt
README.md
```

## Example Endpoints

- `POST /books/` : Create a new book
- `GET /books/` : Get all books
- `GET /books/{book_id}` : Get a book by ID
- `PUT /books/{book_id}` : Update a book
- `DELETE /books/{book_id}` : Delete a book

## Learning RESTful Architecture

- Each endpoint maps to a CRUD operation.
- Data stored in SQLite (`books.db`).
- Try creating, viewing, updating, and deleting books with the API!
