from sqlalchemy import Column,String, DateTime
from datetime import datetime
from .base import Base

class User(Base):
    __tablename__="users"
    id=Column(String,primary_key=True,index=True)
    first_name=Column(String,nullable=False)
    last_name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    password=Column(String,nullable=False)
    created_at=Column(DateTime,default=datetime.now)
    updated_at=Column(DateTime,default=datetime.now,onupdate=datetime.now)