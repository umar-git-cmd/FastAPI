from typing import List

from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Product
from mysite.database.schema import ProductOutSchema, ProductInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session, selectinload

product_router = APIRouter(prefix='/products')

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_router.post('/', response_model=ProductOutSchema)
async def create_product(product: ProductInputSchema, db: Session = Depends(get_db)):
    product = Product(**product.dict())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

@product_router.get('/', response_model=List[ProductOutSchema])
async def list_products(db: Session = Depends(get_db)):
    products = db.query(Product).all()
    return products

@product_router.get('/{product_id}', response_model=ProductOutSchema)
async def detail_product(id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@product_router.put('/{product_id}/', response_model=ProductOutSchema)
async def update_product(product_id: int, product: ProductInputSchema, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()
    if not product_db:
        raise HTTPException(status_code=404, detail="Product not found")
    for key, value in product.dict().items():
        setattr(product_db, key, value)
    db.commit()
    db.refresh(product_db)
    return product_db

@product_router.delete('/{product_id}/', status_code=204)
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).options(selectinload(Product.images), selectinload(Product.product_reviews)) \
                       .filter(Product.id == product_id).first()
    if not product_db:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(product_db)
    db.commit()
