from sqlalchemy import select
from fastapi import APIRouter, HTTPException, Depends, Response, Cookie
from fastapi.security import OAuth2PasswordRequestForm , OAuth2PasswordBearer
from src.schema import SignupUser, LoginUser
from src.config import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from src.model import UserModel
import uuid
from src.utils import hash_password, verify_password
from src.utils import create_access_token, verify_and_create_new_access
from src.service import UserService
auth_router = APIRouter(prefix="/auth",tags=["auth"])

# # oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# @auth_router.post("/signup")
# async def signup(user: SignupUser, db: AsyncSession = Depends(get_db)):
#     try:
#         result = await db.execute(
#             select(UserModel).where(UserModel.email == user.email)
#         )
#         existing_user = result.scalar_one_or_none() 
#         if existing_user:
#             raise HTTPException(status_code=400, detail="User already exists")
#         hashed_password = hash_password(user.password)
#         new_user = UserModel(id=str(uuid.uuid4()), first_name=user.first_name, last_name=user.last_name, email=user.email, password=hashed_password)
#         db.add(new_user)
#         await db.commit()
#         await db.refresh(new_user)
#         return {"id": new_user.id, "message": "User created successfully"}
#     except Exception as e:
#         print(e)
#         raise HTTPException(status_code=500, detail="Internal server error")


# @auth_router.post("/login")
# async def login(login_data: LoginUser , db: AsyncSession = Depends(get_db)):
#     try:
#         result = await db.execute(
#             select(UserModel).where(UserModel.email == login_data.email)
#         )
#         existing_user = result.scalar_one_or_none() 
#         if not existing_user:
#             raise HTTPException(status_code=400, detail="Invalid email")
#         if not verify_password(login_data.password, existing_user.password):
#             raise HTTPException(status_code=400, detail="Invalid password")
#         token = create_access_token({"id": existing_user.id,"email": existing_user.email})    
#         return {"token": token, "message": "User logged in successfully"}
#     except Exception as e:
#         print(e)
#         raise HTTPException(status_code=500, detail="Internal server error")


@auth_router.post("/signup")
async def signup(user: SignupUser, db: AsyncSession = Depends(get_db)):
    try:
        result = await UserService(db).signup(user)
        if result["status_code"] == 201:
            return {"status_code": 201, "message": "User created successfully"}
        else:
            return {"status_code": result["status_code"], "message": result["message"]}
    except Exception as e:
        print(f"Error in signup: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@auth_router.post("/login")
async def login(login_data: LoginUser,response: Response, db: AsyncSession = Depends(get_db)):
    try:
        result = await UserService(db).login(login_data)
        if result["status_code"] != 200:
           return result
        access_token = result["access_token"]
        refresh_token = result["refresh_token"]
        response.set_cookie(
            key="refresh_token",
            value=refresh_token,
            httponly=True,
            secure=True,
            samesite="strict",
            max_age=60*60*24*7   # 7 days
        )
        return {"status_code": 200, "message": "User logged in successfully", "access_token": access_token}
    except Exception as e:
        print(f"Error in login: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@auth_router.post("/logout")
async def logout(response: Response):
    try:
        response.delete_cookie(key="refresh_token")
        return {"status_code": 200, "message": "User logged out successfully"}
    except Exception as e:
        print(f"Error in logout: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@auth_router.get("/refresh")
async def refresh(refresh_token: str = Cookie(None)):
    if not refresh_token:
        raise HTTPException(status_code=401, detail="Refresh token missing")
    try:
        new_access_token = verify_and_create_new_access(refresh_token)
        return {"access_token": new_access_token}
    except HTTPException as he:
        raise he
    except Exception as e:
        print(f"Error in /refresh: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")