from fastapi import APIRouter, Depends, HTTPException
from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageOutSchema, ProductImageInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List



product_image_router = APIRouter(prefix="/product_image")


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_image_router.put('/{image_id}/', response_model=ProductImageOutSchema)
async def update_image(image_id: int, image: ProductImageInputSchema, db: Session = Depends(get_db)):
    image_db = db.query(ProductImage).filter(ProductImage.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=404, detail="Image not found")
    for key, value in image.dict().items():
        setattr(image_db, key, value)
    db.commit()
    db.refresh(image_db)
    return image_db

@product_image_router.delete('/{image_id}/', status_code=204)
async def delete_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(ProductImage).filter(ProductImage.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=404, detail="Image not found")
    db.delete(image_db)
    db.commit()