from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from .base import Base  

class Book(Base):
    __tablename__="books"
    
    id=Column(String,primary_key=True,index=True)
    title=Column(String,index=True)
    author=Column(String,index=True)
    description=Column(String,index=True)
    price=Column(Float,index=True)
    quantity=Column(Integer,index=True)
    created_at=Column(DateTime,default=datetime.now)
    updated_at=Column(DateTime,default=datetime.now,onupdate=datetime.now)
    