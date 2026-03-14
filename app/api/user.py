from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert
from app.db.session import get_db
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/")
async def create_user(
    name: str,
    email: str,
    age: int,
    monthly_income: int,
    db: AsyncSession = Depends(get_db)
):
    stmt = insert(User).values(
        name=name,
        email=email,
        age=age,
        monthly_income=monthly_income
    )
    await db.execute(stmt)
    await db.commit()

    return {"message": "User created successfully"}