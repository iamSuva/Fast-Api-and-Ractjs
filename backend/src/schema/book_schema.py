from pydantic import BaseModel
from typing import Optional

class Book(BaseModel):
    title: str
    author: str
    description: str
    price: float
    quantity: int

class UpdateBook(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
