from fastapi import APIRouter, Depends, HTTPException
from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageInputSchema, ProductImageOutSchema, ProductOutSchema, ProductInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


productimage_router = APIRouter(prefix='/productimage', tags=['Productimage CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@productimage_router.post('/', response_model=ProductOutSchema)
async def create_productimage(productimage: ProductInputSchema, db: Session = Depends(get_db)):
    productimage_db = ProductImage(**productimage.dict())
    db.add(productimage_db)
    db.commit()
    db.refresh(productimage_db)
    return productimage_db

@productimage_router.get('/', response_model=List[ProductOutSchema])
async def list_productimages(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()

@productimage_router.get('/{productimage_id}', response_model=ProductOutSchema)
async def detail_subcategory(productimage_id: int, db: Session = Depends(get_db)):
    productimage_db = db.query(ProductImage).filter(ProductImage.id == productimage_id).first()
    if not productimage_db:
        raise HTTPException(detail="Subcategory not found", status_code=400)
    return productimage_db



@productimage_router.put('/{productimage_id}', response_model=dict)
async def detail_category(productimage_id: int, productimage: ProductInputSchema, db: Session = Depends(get_db)):
    productimage_db = db.query(ProductImage).filter(ProductImage.id==productimage_id).first()
    if not productimage_db:
        raise HTTPException(detail="Мындай категори жок ",status_code=400)

    for productimage_key, productimage_value in productimage.dict().items():
        setattr(productimage_db,productimage_key, productimage_value)

    db.commit()
    db.refresh(productimage_db)
    return {'message': 'Категори озгорулду'}

@productimage_router.delete('/{product_id}', response_model=dict)
async def delete_category(productimage_id: int, db: Session = Depends(get_db)):
    productimage_db = db.query(ProductImage).filter(ProductImage.id==productimage_id).first()
    if not productimage_db:
        raise HTTPException(detail="Мындай категори жок ",status_code=400)

    db.delete(productimage_db)
    db.commit()
    return {'message': 'Категори удалить болду'}










