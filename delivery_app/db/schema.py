from typing import Optional
from delivery_app.db.models import StatusChoices,STATUS_COURIER_CHOICES,STATUS_ORDER_CHOICES
from pydantic import BaseModel
from datetime import datetime


class UserProfileSchema(BaseModel):
    id:int
    first_name:str
    last_name:str
    username:str
    password:str
    phone_number:Optional[str]
    profile_image:Optional[str]
    age:Optional[int]
    status:StatusChoices
    date_register:datetime


class CategorySchema(BaseModel):
    id:int
    category_name:str

class StoreSchema(BaseModel):
    id:int
    store_name:str
    store_description:str
    store_image:str
    address:str
    category_id:int
    owner_id:int
    
class CantactSchema(BaseModel):
    id:int
    title:str
    cantact_number:Optional[str]
    social_network:Optional[str]
    store_id:int
        
    
class ProductSchema(BaseModel):
    id:int
    product_name:str
    description:str
    product_image:str
    price:float
    store_id:int

    
    
class CourierSchema(BaseModel):
   id:int
   status_courier:STATUS_COURIER_CHOICES
   user_id:int
   


class OrderSchema(BaseModel):
    id:int
    status:STATUS_ORDER_CHOICES
    delivery_address: str
    client_id: int
    products_id:int
    delivery_address:int
    courier_id:int





class ComboProductSchema(BaseModel):
    id:int
    product_name:str
    description:str
    product_image:str
    price:float
    store_id:int
    




    





