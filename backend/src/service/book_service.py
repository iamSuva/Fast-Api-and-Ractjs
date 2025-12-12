# src/service/book_service.py
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from src.model import BookModel
from src.schema import Book, UpdateBook
import uuid
from src.crud.base import CRUDBase
class BookService(CRUDBase):
    def __init__(self, db: AsyncSession):
        super().__init__(BookModel, db)

    async def get_all_books(self) :
        try:
            books = await self.get_all()
            if not books:
                return {"status_code": 200, "message": "No books found", "books": []}
            return {"status_code": 200, "message": "Books fetched successfully", "books": books}
        except Exception as e:
            print(f"Error in get_all_books: {e}")
            return {"status_code": 500, "message": str(e)}

    async def get_book_by_id(self, book_id: str):
        try:
            book = await self.get("id", book_id)
            if not book:
                return {"status_code": 404, "message": "Book not found"}
            return {"status_code": 200, "message": "Book fetched successfully", "book": result}
        except Exception as e:
            print(f"Error in get_book_by_id: {e}")
            return {"status_code": 500, "message": str(e)}

    async def create_book(self, book_data: Book) :
        try:
            new_book = book_data.model_dump()
            new_book["id"] = str(uuid.uuid4())
            book = await self.create(new_book)
            return {"status_code": 201, "message": "Book created successfully", "book": book.id}
        except Exception as e:
            print(f"Error in create_book: {e}")
            return {"status_code": 500, "message": str(e)}

    async def update_book(self, book_id: str, book_data: UpdateBook):
        try:
            existing_book = await self.get("id", book_id)
            if not existing_book:
                return {"status_code": 404, "message": "Book not found"}
            
            # Only update fields that are not None (PATCH semantics)
            if book_data.title is not None:
                existing_book.title = book_data.title
            if book_data.author is not None:
                existing_book.author = book_data.author
            if book_data.description is not None:
                existing_book.description = book_data.description
            if book_data.price is not None:
                existing_book.price = book_data.price
            if book_data.quantity is not None:
                existing_book.quantity = book_data.quantity

            book = await self.update(existing_book, book_data.model_dump())
            return {"status_code": 200, "message": "Book updated successfully", "book": book}
        except Exception as e:
            print(f"Error in update_book: {e}")
            return {"status_code": 500, "message": str(e)}

    async def delete_book(self, book_id: str):
        try:
            existing_book = await self.get("id", book_id)
            if not existing_book:
                return {"status_code": 404, "message": "Book not found"}

            book_id = await self.delete(existing_book)
            return {"status_code": 200, "message": "Book deleted successfully", "book_id": book_id}
        except Exception as e:
            print(f"Error in delete_book: {e}")
            return {"status_code": 500, "message": str(e)}
