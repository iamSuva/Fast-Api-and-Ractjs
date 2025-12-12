from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from src.crud.base import CRUDBase
from src.model import UserModel
from src.schema import SignupUser, LoginUser
from src.utils import hash_password, verify_password, create_access_token, create_refresh_token
import uuid


class UserService(CRUDBase):
    def __init__(self, db: AsyncSession):
        super().__init__(UserModel, db)

    async def signup(self, user: SignupUser):
        try:
            existing_user = await self.get("email", user.email)
            if existing_user:
                return {"status_code": 400, "message": "User already exists"}

            hashed_password = hash_password(user.password)
            new_user = user.model_dump()
            new_user["id"] = str(uuid.uuid4())
            new_user["password"] = hashed_password
            user = await self.create(new_user)
            return {"status_code": 201, "message": "User created successfully", "user": user.id}
        except Exception as e:
            print(f"Error in signup: {e}")
            raise HTTPException(status_code=500, detail="Internal server error")

    async def login(self, login_data: LoginUser):
        try:
            user = await self.get("email", login_data.email)
            if not user:
                return {"status_code": 400, "message": "Invalid email"}
            if not verify_password(login_data.password, user.password):
                return {"status_code": 400, "message": "Invalid password"}
            access_token = create_access_token({"id": user.id, "email": user.email})
            refresh_token = create_refresh_token({"id": user.id, "email": user.email})

            return {"status_code": 200, "message": "User logged in successfully", "access_token": access_token, "refresh_token": refresh_token}
        except Exception as e:
            print(f"Error in login: {e}")
            raise HTTPException(status_code=500, detail="Internal server error")



