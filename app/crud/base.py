from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

class CRUDBase:
    def __init__(self, model):
        self.model = model

    async def get(self, db: AsyncSession, id: int):
        result = await db.execute(select(self.model).where(self.model.id == id))
        return result.scalar_one_or_none()

    async def delete(self, db: AsyncSession, obj) -> None:
        await db.delete(obj)
        await db.commit()
