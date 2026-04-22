from sqlalchemy.orm import Session, joinedload
from . import models

# -------- CATEGORY --------
def get_categories(db: Session, skip: int, limit: int):
    return db.query(models.Category).offset(skip).limit(limit).all()

def get_category(db: Session, category_id: int):
    return db.query(models.Category).filter(models.Category.id == category_id).first()

def create_category(db: Session, category):
    db_category = models.Category(name=category.name)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def update_category(db: Session, category_id: int, category):
    db_category = get_category(db, category_id)
    if db_category:
        db_category.name = category.name
        db.commit()
        db.refresh(db_category)
    return db_category

def delete_category(db: Session, category_id: int):
    db_category = get_category(db, category_id)
    if db_category:
        db.delete(db_category)
        db.commit()
    return db_category


# -------- PRODUCT --------
def get_products(db: Session, skip: int, limit: int):
    return db.query(models.Product)\
        .options(joinedload(models.Product.category))\
        .offset(skip).limit(limit).all()

def get_product(db: Session, product_id: int):
    return db.query(models.Product)\
        .options(joinedload(models.Product.category))\
        .filter(models.Product.id == product_id).first()

def create_product(db: Session, product):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def update_product(db: Session, product_id: int, product):
    db_product = get_product(db, product_id)
    if db_product:
        db_product.name = product.name
        db_product.price = product.price
        db_product.category_id = product.category_id
        db.commit()
        db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    db_product = get_product(db, product_id)
    if db_product:
        db.delete(db_product)
        db.commit()
    return db_product