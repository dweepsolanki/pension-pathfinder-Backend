from fastapi import FastAPI
from sqlalchemy import text

from app.db.session import engine
from app.db.init_db import init_db

from app.api.user import router as user_router
from app.api.projection import router as projection_router

app = FastAPI(
    title="Pension Intelligence API",
    version="1.0.0"
)

# Register routers AFTER app creation
app.include_router(user_router)
app.include_router(projection_router)

@app.on_event("startup")
async def on_startup():
    await init_db()


@app.get("/")
async def root():
    return {"message": "Backend running"}


@app.get("/db-test")
async def db_test():
    async with engine.begin() as conn:
        result = await conn.execute(text("SELECT 1"))
        return {"db_status": "connected", "result": result.scalar()}