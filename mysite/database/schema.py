from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoices
from datetime import date, datetime


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    date_registered: date

class UserLoginSchema(BaseModel):
    password: str
    username: str

class CategoryInputSchema(BaseModel):
    category_name: str
    category_image: str

class CategoryOutSchema(BaseModel):
    id: int
    category_name: str
    category_image: str

class SubCategoryInputSchema(BaseModel):
    subcategory_name: str
    category_id: int

class SubCategoryOutSchema(BaseModel):
    id: int
    subcategory_name: str

class ProductInputSchema(BaseModel):
    product_name: str
    price: str
    article_number: int
    description: str
    video: str
    product_type: bool
    created: datetime

class ProductOutSchema(BaseModel):
    id: int
    product_name: str
    price: str
    article_number: int
    description: str
    video: str
    product_type: bool
    created: datetime

class ProductImageInputSchema(BaseModel):
    image:str

class ProductImageOutSchema(BaseModel):
    id: int
    image:str


class ReviewInputSchema(BaseModel):
    text: str
    stars: int
    create_date: datetime
    user_id: int
    product_id: int


class ReviewOutSchema(BaseModel):
    id: int
    text: str
    stars: int
    create_date: datetime


