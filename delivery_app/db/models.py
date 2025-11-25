from delivery_app.db.database import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer, String,Enum,DateTime,ForeignKey,Text,DECIMAL
from typing import Optional,List
from enum import Enum as PyEnum
from datetime import datetime
from passlib.hash import bcrypt


class StatusChoices(str,PyEnum):
    client ='client'
    owner ='owner'
    courier = 'courier'
class UserProfile(Base):

    __tablename__= 'user_profile'

    id:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    first_name:Mapped[str] = mapped_column(String(32))
    last_name:Mapped[str] = mapped_column(String(32))
    username:Mapped[str] = mapped_column(String,unique=True)
    hashed_password: Mapped[str] = mapped_column(String,nullable=False)
    phone_number:Mapped[Optional[str]]=mapped_column(String,nullable=True)
    profile_image:Mapped[Optional[str]] = mapped_column(String,nullable=True)
    age :Mapped[Optional[int]] =mapped_column(Integer,nullable=True)
    status:Mapped[StatusChoices] =mapped_column(Enum(StatusChoices),default=StatusChoices.client)
    date_register: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow())

    store_owner:Mapped[List['Store']] = relationship('Store',back_populates='owner',
                                                     cascade='all, delete-orphan')

    client_order:Mapped[List['Order']]=relationship('Order',back_populates='client',
                                                    cascade='all, delete-orphan')
    courier_user:Mapped[List['Courier']]=relationship('Courier',back_populates='user',
                                                      cascade='all,delete-orphan')
    token:Mapped[List['RefreshToken']] =relationship('RefreshToken',back_populates='user')

    def set_passwords(self,password:str):
        self.hashed_password = bcrypt.hash(password)

    def check_password(self,password:str):
        return bcrypt.verify(password,self.hashed_password)


    def __str__(self):
        return self.status
class RefreshToken(Base):
    __tablename__= 'refresh_token'


    id:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    token:Mapped[str]=mapped_column(String,unique=True,nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow())
    user_id:Mapped[int]=mapped_column(ForeignKey('user_profile.id'))
    user:Mapped['UserProfile'] =relationship('UserProfile',back_populates='token')






class Category(Base):

    __tablename__= 'category'

    id:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    category_name: Mapped[str] = mapped_column(String(32),unique=True)
    store_category:Mapped[List['Store']] =relationship('Store',back_populates='category',
                                                       cascade='all,delete-orphan')





class Store(Base):

    __tablename__= 'store'
    id:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    store_name:Mapped[str]=mapped_column(String(60))
    category_id:Mapped[int]= mapped_column(ForeignKey('category.id'))
    category:Mapped['Category']=relationship(Category,back_populates='store_category' )
    store_description:Mapped[str] =mapped_column(Text)
    store_image:Mapped[str] = mapped_column(String,nullable=True)
    address:Mapped[str] =mapped_column(String(64))
    owner_id:Mapped[int] =mapped_column(ForeignKey('user_profile.id'))
    owner:Mapped['UserProfile']=relationship('UserProfile',back_populates='store_owner')

    store_cantact:Mapped[List['Cantact']] = relationship('Cantact',back_populates='store',cascade= 'all,delete-orphan')
    products:Mapped[List['Product']]=relationship('Product',back_populates='product_store',cascade='all,delete-orphan')
    combo_products: Mapped[List['ComboProduct']]=relationship('ComboProduct',back_populates='combo_store',cascade='all,delete-orphan')



class Cantact(Base):
    __tablename__= 'cantact'
    id:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    title:Mapped[str]=mapped_column(String(60))
    cantact_number:Mapped[Optional[str]]=mapped_column(String,nullable=True)
    social_network:Mapped[Optional[str]]=mapped_column(String,nullable=True)
    store_id:Mapped[int] =mapped_column(ForeignKey('store.id'))
    store:Mapped['Store'] =relationship(Store,back_populates='store_cantact')


class Product(Base):
    __tablename__ = 'product'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_name:Mapped[str] =mapped_column(String(64))
    description:Mapped[str]=mapped_column(Text)
    product_image:Mapped[str]=mapped_column(String)
    price:Mapped[float] = mapped_column(DECIMAL(10,2))
    store_id:Mapped[int]=mapped_column(ForeignKey('store.id'))
    product_store:Mapped['Store']=relationship(Store,back_populates='products')
    products_order:Mapped[List['Order']]=relationship('Order',back_populates='products',cascade='all,delete-orphan')


class ComboProduct(Base):
    __tablename__ = 'comboproduct'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_name:Mapped[str] =mapped_column(String(64))
    description:Mapped[str]=mapped_column(Text)
    product_image:Mapped[str]=mapped_column(String)
    price:Mapped[float] = mapped_column(DECIMAL(10,2))
    store_id:Mapped[int]=mapped_column(ForeignKey('store.id'))
    combo_store:Mapped['Store']=relationship(Store,back_populates='combo_products')


class STATUS_COURIER_CHOICES(str,PyEnum):
    available ='available'
    busy = 'busy'





class Courier(Base):
    __tablename__ = 'courier'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id:Mapped[int]=mapped_column(ForeignKey('user_profile.id'))
    user:Mapped['UserProfile'] =relationship(UserProfile,back_populates='courier_user')
    status_courier:Mapped[STATUS_COURIER_CHOICES] =mapped_column(Enum(STATUS_COURIER_CHOICES),default=STATUS_COURIER_CHOICES.available)
    courier_order:Mapped[List['Order']] =relationship('Order',back_populates='courier',
                                                      cascade='all,delete-orphan')

class STATUS_ORDER_CHOICES(str,PyEnum):
    awaiting_processing ='Awaiting_processing'
    In_the_process_of_delivery = 'In_the_process_of_delivery'
    Delivered = 'Delivered'
    Canceled = 'Canceled'


class Order(Base):
    __tablename__ = 'order'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    client_id:Mapped[int]= mapped_column(ForeignKey('user_profile.id'))
    client:Mapped['UserProfile'] =relationship(UserProfile, back_populates='client_order')
    products_id:Mapped[int]=mapped_column(ForeignKey('product.id'))
    products:Mapped['Product']=relationship(Product,back_populates='products_order')
    status:Mapped[STATUS_ORDER_CHOICES] = mapped_column(Enum(STATUS_ORDER_CHOICES),default=STATUS_ORDER_CHOICES.awaiting_processing)
    delivery_address:Mapped[str]=mapped_column(String(64))
    courier_id:Mapped[int]=mapped_column(ForeignKey('courier.id'))
    courier:Mapped['Courier']=relationship(Courier,back_populates='courier_order')







