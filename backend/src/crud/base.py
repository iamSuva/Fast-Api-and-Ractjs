from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

class CRUDBase:
    def __init__(self, model, db: AsyncSession):
        self.model = model
        self.db = db
    async def get_all(self):
        try:
            result = await self.db.execute(select(self.model))
            return result.scalars().all()
        except SQLAlchemyError as e:
            await self.db.rollback()
            print(f"DB Error in get_all: {e}")
            raise

    async def get(self, field_name: str, value):
        """
        Get a single record by any field dynamically.
        Example: await get("id", 123) or await get("email", "abc@example.com")
        Handles not found case by returning None.
        """
        try:
            column = getattr(self.model, field_name)
            result = await self.db.execute(select(self.model).where(column == value))
            obj = result.scalar_one_or_none()
            if obj is None:
                print(f"{self.model.__name__} with {field_name}={value} not found.")
                return None
            return obj
        except AttributeError:
            raise ValueError(f"{self.model.__name__} has no field {field_name}")
        except SQLAlchemyError as e:
            await self.db.rollback()
            print(f"DB Error in get: {e}")
            raise

    async def get_all(self):
        try:
            result = await self.db.execute(select(self.model))
            return result.scalars().all()
        except SQLAlchemyError as e:
            await self.db.rollback()
            print(f"DB Error in get_all: {e}")
            raise

    async def create(self, obj_in: dict):
        try:
            obj = self.model(**obj_in)
            self.db.add(obj)
            await self.db.commit()
            await self.db.refresh(obj)
            return obj
        except SQLAlchemyError as e:
            await self.db.rollback()
            print(f"DB Error in create: {e}")
            raise

    async def update(self, obj, obj_in: dict):
        try:
            for key, value in obj_in.items():
                if value is not None:
                    setattr(obj, key, value)

            await self.db.commit()
            await self.db.refresh(obj)
            return obj
        except SQLAlchemyError as e:
            await self.db.rollback()
            print(f"DB Error in update: {e}")
            raise

    async def delete(self, obj):
        try:
            obj_id = getattr(obj, "id", None)
            await self.db.delete(obj)
            await self.db.commit()
            return obj_id
        except SQLAlchemyError as e:
            await self.db.rollback()
            print(f"DB Error in delete: {e}")
            raise
