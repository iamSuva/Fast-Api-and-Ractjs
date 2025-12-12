from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routes import book_router
from src.config import engine
from src.model import BaseModel
from src.routes import auth_router

app = FastAPI()

#create all tables (async version)
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.create_all)

@app.get("/")
def test():
    return {"message": "Hello World"}

app.include_router(book_router)
app.include_router(auth_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)