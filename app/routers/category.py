from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..dependencies import get_db

router = APIRouter()

@router.get("/categories")
def get_categories(page: int = 1, db: Session = Depends(get_db)):
    limit = 10
    skip = (page - 1) * limit
    return crud.get_categories(db, skip, limit)

@router.post("/categories")
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db, category)

@router.get("/categories/{id}")
def get_category(id: int, db: Session = Depends(get_db)):
    category = crud.get_category(db, id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.put("/categories/{id}")
def update_category(id: int, category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.update_category(db, id, category)

@router.delete("/categories/{id}")
def delete_category(id: int, db: Session = Depends(get_db)):
    return crud.delete_category(db, id)