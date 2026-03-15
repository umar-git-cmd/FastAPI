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
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    date_registered: date


class CategoryInputSchema(BaseModel):
    category_image: str
    category_name: str



class ProductInputSchema(BaseModel):
    product_name: str
    price: int
    article_number: int
    description: str
    video: Optional[str]
    product_type: bool



class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name: str

class ProductOutSchema(BaseModel):
    id: int
    price: int
    product_name: str
    article_number: int
    description: str
    video: Optional[str]
    product_type: bool
    created: datetime

class SubCategoryInputSchema(BaseModel):
    sub_category_name: str

class SubCategoryOutSchema(BaseModel):
    id: int
    sub_category_name: str

class ProductImageInputSchema(BaseModel):
    image: str

class ProductImageOutSchema(BaseModel):
    id: int
    image: str

class ProductImageInputSchema(BaseModel):
    image: str
    product_id: int

class ProductImageOutSchema(BaseModel):
    id: int
    image: str
    product_id: int


class ReviewInputSchema(BaseModel):
    text: str
    stars: int

class ReviewOutSchema(BaseModel):
    id: int
    text: str
    stars: int
    created_date: datetime

