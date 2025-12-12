from fastapi import APIRouter, HTTPException, Depends
from src.schema import Book, UpdateBook
from src.config import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.model import BookModel
import uuid
from src.utils import get_current_user
from src.service import BookService
book_router = APIRouter(prefix="/books",tags=["books"])

@book_router.get("/")
async def get_all_books(db: AsyncSession = Depends(get_db)):
    try:
        books = await BookService(db).get_all_books()
        if books["status_code"] == 200:
            return {"status_code": 200, "message": "Books fetched successfully", "books": books["books"]}
        else:
            return {"status_code": books["status_code"], "message": books["message"]}
    except Exception as e:
        print(f"Error in get_all_books: {e}")
        return {"status_code": 500, "message": str(e)}


@book_router.get("/{id}")
async def get_book_by_id(id: str, db: AsyncSession = Depends(get_db)):
    try:
        result = await BookService(db).get_book_by_id(id)
        if result["status_code"] == 200:
            return {"status_code": 200, "message": "Book fetched successfully", "book": result["book"]}
        else:
            return {"status_code": result["status_code"], "message": result["message"]}
    except Exception as e:
        print(f"Error in get_book_by_id: {e}")
        return {"status_code": 500, "message": str(e)}

@book_router.post("/")
async def create_book(book: Book, db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_user)):
    try:
        result = await BookService(db).create_book(book)
        if result["status_code"] == 201:
            return {"status_code": 201, "message": "Book created successfully", "book": result["book"]}
        else:
            return {"status_code": result["status_code"], "message": result["message"]}
    except Exception as e:
        print(f"Error in create_book: {e}")
        return {"status_code": 500, "message": str(e)}


@book_router.put("/{id}")
async def update_book(id: str, book: UpdateBook, db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_user)):
    try:
        result = await BookService(db).update_book(id, book)
        if result["status_code"] == 200:
            return {"status_code": 200, "message": "Book updated successfully", "book": result["book"]}
        else:
            return {"status_code": result["status_code"], "message": result["message"]}
    except Exception as e:
        print(f"Error in update_book: {e}")
        return {"status_code": 500, "message": str(e)}

@book_router.delete("/{id}")
async def delete_book(id: str, db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_user)):
    try:
        result = await BookService(db).delete_book(id)
        if result["status_code"] == 200:
            return {"status_code": 200, "message": "Book deleted successfully", "book_id": result["book_id"]}
        else:
            return {"status_code": result["status_code"], "message": result["message"]}
    except Exception as e:
        print(f"Error in delete_book: {e}")
        return {"status_code": 500, "message": str(e)}

# @book_router.get("/")
# async def get_all_books(db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_user)):
#     try:
#         result = await db.execute(select(BookModel))
#         books = result.scalars().all()
#         return {"books": [{
#             "id": book.id,
#             "title": book.title,
#             "author": book.author,
#             "description": book.description,
#             "price": book.price,
#             "quantity": book.quantity
#         } for book in books]}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# @book_router.post("/")
# async def create_book(book: Book, db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_user)):
#     try:    
#         id=str(uuid.uuid4())
#         new_book = BookModel(id=id,title=book.title, author=book.author, description=book.description, price=book.price, quantity=book.quantity)
#         db.add(new_book)
#         await db.commit()
#         await db.refresh(new_book)
#         return {"status_code": 201, "message": "Book created successfully", "book": new_book.id}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# @book_router.get("/{id}")
# async def get_book_by_id(id: str, db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_user)):
#     try:
#         result = await db.execute(select(BookModel).where(BookModel.id == id))
#         book = result.scalar_one_or_none()
#         if not book:
#             raise HTTPException(status_code=404, detail="Book not found")
#         return {"book": {
#             "id": book.id,
#             "title": book.title,
#             "author": book.author,
#             "description": book.description,
#             "price": book.price,
#             "quantity": book.quantity
#         }}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# @book_router.put("/{id}")
# async def update_book(id: str, book: Book, db: AsyncSession = Depends(get_db), user: dict = Depends(get_current_user)):
#     try:
#         result = await db.execute(select(BookModel).where(BookModel.id == id))
#         existing_book = result.scalar_one_or_none()
#         if not existing_book:
#             raise HTTPException(status_code=404, detail="Book not found")
        
#         existing_book.title = book.title
#         existing_book.author = book.author
#         existing_book.description = book.description
#         existing_book.price = book.price
#         existing_book.quantity = book.quantity
        
#         await db.commit()
#         await db.refresh(existing_book)
        
#         return {"book": {
#             "id": existing_book.id,
#             "title": existing_book.title,
#             "author": existing_book.author,
#             "description": existing_book.description,
#             "price": existing_book.price,
#             "quantity": existing_book.quantity
#         }, "message": "Book updated successfully"}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# @book_router.delete("/{id}")
# async def delete_book(id: str, db: AsyncSession = Depends(get_db), user: dict = Depends(get_current_user)):
#     try:
#         result = await db.execute(select(BookModel).where(BookModel.id == id))
#         book = result.scalar_one_or_none()
#         if not book:
#             raise HTTPException(status_code=404, detail="Book not found")
        
#         await db.delete(book)
#         await db.commit()
#         return {"message": "Book deleted successfully"}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))