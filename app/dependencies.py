from fastapi import HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from .database import SessionLocal


def get_db():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database is unavailable. Check MySQL credentials and grants. {exc}",
        )
    try:
        yield db
    finally:
        db.close()