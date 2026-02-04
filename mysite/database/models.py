from email.policy import default

from sqlalchemy.testing.pickleable import User

from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Date, ForeignKey, Text, Boolean, DateTime
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime

class StatusChoices(str, PyEnum):
    gold = "gold"
    silver = "silver"
    bronze = "bronze"
    simple = "simple"

class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] =  mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(50))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True )
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True )
    status: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), default=StatusChoices.silver)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today())
    user_review: Mapped[List['Review']] = relationship(back_populates="users",
                                                      cascade="all, delete-orphan",)

class Category(Base):
    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_image: Mapped[str] = mapped_column(String)
    category_name: Mapped[str] = mapped_column(String(20))
    subcategory: Mapped[List['SubCategory']] = relationship(back_populates="category",
                                                            cascade="all, delete-orphan")



class SubCategory(Base):
    __tablename__ = 'subcategory'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    sub_category_name: Mapped[str] = mapped_column(String(50))
    category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))
    category: Mapped[Category] = relationship(Category, back_populates='subcategories')
    sub_products: Mapped[List['Product']] = relationship(back_populates='subcategory_',
                                                         cascade='all, delete-orphan')


class Product(Base):
    __tablename__ = 'product'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    subcategory_id: Mapped[int] = mapped_column(ForeignKey('subcategory.id'))
    subcategory: Mapped[SubCategory] = relationship(SubCategory, back_populates="sub_products")
    product_name: Mapped[str] = mapped_column(String(50))
    price: Mapped[int] = mapped_column(Integer)
    article_number: Mapped[int] = mapped_column(Integer, unique=True)
    description: Mapped[str] = mapped_column(Text)
    video:  Mapped[Optional[str]] = mapped_column(String, nullable=True)
    product_type: Mapped[bool] = mapped_column(Boolean)
    created: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    images: Mapped[List['images']] = relationship(back_populates='product',
                                                 cascade='all, delete-orphan')



class ProductImage(Base):
    __tablename__ = 'product_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    image: Mapped[str] = mapped_column(String)
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped[Product] = relationship(back_populates="images")
    product_review: Mapped[List['product_review']] = relationship(back_populates='products ',
                                                                   cascade='all, delete-orphan' )



class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    users: Mapped[User] = relationship(back_populates="user_review")
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    products: Mapped[Product] = relationship(back_populates='product_review')
    text: Mapped[Text] = mapped_column(Text)
    stars: Mapped[Mapped[int]] = mapped_column(Integer)
    created_date: Mapped[date] = mapped_column(DateTime, default=date.today)
