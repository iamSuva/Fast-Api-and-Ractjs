from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker


# Async database URL (note: postgresql+asyncpg instead of postgresql)
db_url = "postgresql+asyncpg://postgres:password@localhost:5432/books-api-db"

# Create async engine
engine = create_async_engine(db_url, pool_size=10, max_overflow=20)

# Create async session factory
AsyncSessionLocal = async_sessionmaker(
    engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)

# Dependency to get database session
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
