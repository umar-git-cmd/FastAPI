from typing import List

from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Category
from mysite.database.schema import CategoryOutSchema, CategoryInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session


category_router = APIRouter(prefix='/category')

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@category_router.post('/', response_model=CategoryOutSchema)
async def create_category(category: CategoryInputSchema, db:  Session = Depends(get_db)):
    category_db = Category(**category.dict())
    db.add(category_db)
    db.commit()
    db.refresh(category_db)

    return category_db

@category_router.get('/', response_model=List[CategoryOutSchema])
async def list_category(db: Session = Depends(get_db)):
    categories = db.query(Category).all()
    return categories

@category_router.get('/{category_id}', response_model=CategoryOutSchema)
async def detail_category(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(status_code=404, detail="Category not found")
    return category_db



