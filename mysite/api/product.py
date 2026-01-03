from fastapi import APIRouter, Depends, HTTPException
from mysite.database.models import Product
from mysite.database.schema import ProductInputSchema, ProductOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

product_router = APIRouter(prefix='/product',tags=['Product CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_router.post("/", response_model=ProductOutSchema)
async def create_product(product: ProductInputSchema, db: Session = Depends(get_db)):
    products_db = Product(**product.dict())
    db.add(products_db)
    db.commit()
    db.refresh(products_db)
    return products_db

@product_router.get("/", response_model=List[ProductOutSchema])
async def list_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@product_router.get("/{product_id}", response_model=ProductOutSchema)
async def detail_subcategory(product_id: int, db: Session = Depends(get_db)):
    products_db = db.query(Product).filter(Product.id == product_id).first()
    if not products_db:
        raise HTTPException(detail="Subcategory not found", status_code=400)
    return products_db

@product_router.put('/{product_id}', response_model=dict)
async def detail_category(product_id: int, category: ProductInputSchema, db: Session = Depends(get_db)):
    products_db = db.query(Product).filter(Product.id==product_id).first()
    if not products_db:
        raise HTTPException(detail="Мындай категори жок ",status_code=400)

    for product_key, product_value in category.dict().items():
        setattr(products_db,product_key, product_value )

    db.commit()
    db.refresh(products_db)
    return {'message': 'Категори озгорулду'}

@product_router.delete('/{product_id}', response_model=dict)
async def delete_category(product_id: int, db: Session = Depends(get_db)):
    products_db = db.query(Product).filter(Product.id==product_id).first()
    if not products_db:
        raise HTTPException(detail="Мындай категори жок ",status_code=400)

    db.delete(products_db)
    db.commit()
    return {'message': 'Категори удалить болду'}




