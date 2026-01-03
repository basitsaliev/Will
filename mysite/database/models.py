from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String ,Enum, Date, ForeignKey, Text, Boolean, DateTime
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime

class StatusChoices(str, PyEnum):
    gold = 'gold',
    silver = 'silver',
    bronze = 'bronze',
    simple = 'simple',


class UserProfile(Base):
    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name : Mapped[str] = mapped_column(String(30))
    last_name : Mapped[str] = mapped_column(String(30))
    username : Mapped[str] = mapped_column(String(50), unique=True)
    email : Mapped[str] = mapped_column(String, unique=True)
    password : Mapped[str] = mapped_column(String)
    age : Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number : Mapped[Optional[str]] = mapped_column(String, unique=True)
    status : Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), default=StatusChoices.simple)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today)

    reviews: Mapped[List['Review']] = relationship(back_populates='user',
                                                   cascade='all, delete-orphan')
    refresh_tokens:Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                               cascade='all, delete-orphan')

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    token_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='refresh_tokens')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Category(Base):
    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_name: Mapped[str] = mapped_column(String(50), unique=True)
    category_image: Mapped[str] = mapped_column(String)
    subcategories: Mapped[List['SubCategory']] = relationship('SubCategory',
                                                               back_populates='category',
                                                               cascade='all, delete-orphan')
class SubCategory(Base):
    __tablename__ = 'subcategory'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    subcategory_name: Mapped[str] = mapped_column(String(50))
    category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))
    category: Mapped[Category] = relationship(Category, back_populates='subcategories')
    productss: Mapped[List['Product']] = relationship('Product',back_populates='subcategory',
                                                       cascade='all, delete-orphan')

class Product(Base):
    __tablename__ = 'product'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    subcategory_id: Mapped[int] = mapped_column(ForeignKey('subcategory.id'))
    subcategory : Mapped[SubCategory] = relationship(SubCategory, back_populates='productss')
    product_name: Mapped[str] = mapped_column(String)
    price : Mapped[int] = mapped_column(Integer)
    article_number: Mapped[int] = mapped_column(Integer, unique=True)
    description: Mapped[str] = mapped_column(Text)
    video: Mapped[str] = mapped_column(String)
    product_type: Mapped[bool] = mapped_column(Boolean)
    create_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    images: Mapped[List['ProductImage']] = relationship(back_populates='product',
                                                        cascade='all, delete-orphan')
    reviewsd: Mapped[List['Review']] = relationship(back_populates='products',
                                                    cascade='all, delete-orphan')


class ProductImage(Base):
    __tablename__ = 'product_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    image: Mapped[str] = mapped_column(String)
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped[Product] = relationship(Product, back_populates='images')

class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='reviews')
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    products: Mapped[Product] = relationship(Product, back_populates='reviewsd')
    text: Mapped[str] = mapped_column(Text)
    stars: Mapped[int] = mapped_column(Integer)
    create_date: Mapped[datetime] = mapped_column(Date, default=datetime.utcnow)




