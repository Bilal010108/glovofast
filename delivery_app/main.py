from fastapi import status
from fastapi import Depends,HTTPException

from delivery_app.api.endpoints.auth import auth_router
from delivery_app.db.models import Category, Store, Product, ComboProduct, Cantact, Order, Courier,UserProfile,RefreshToken
from delivery_app.db.schema import (CategorySchema, StoreSchema, ProductSchema, ComboProductSchema, CantactSchema,
                                    OrderSchema, CourierSchema, UserProfileSchema)
from delivery_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List,Optional
import uvicorn
from config import  SECRET_KEY,ACCESS_TOKEN_EXPIRE_MINUTES,REFRESH_TOKEN_EXPIRE_DAYS,ALGORITHM
from jose import jwt
from passlib.context import CryptContext
from fastapi.security import  OAuth2PasswordBearer,OAuth2PasswordRequestForm
from datetime import timedelta, datetime
import redis.asyncio as redis
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi_limiter import FastAPILimiter
from fastapi_limiter.depends import RateLimiter
from delivery_app.api.endpoints import (auth,cantact,category,comboproduct,
                                        courier,order,product,store, social_auth)
from delivery_app.admin.setup import setup
import uvicorn
from starlette.middleware.sessions import SessionMiddleware
from delivery_app.config import SECRET_KEY


async def init_redis():
    return redis.Redis.from_url('redis://localhost',encoding='utf-8',decode_responses=True)


@asynccontextmanager
async def lifespan(app:FastAPI):
    redis = await  init_redis()
    await FastAPILimiter.init(redis)
    yield
    await redis.close()


delivery_app = FastAPI(title='Glovo', lifespan=lifespan)
delivery_app.add_middleware(SessionMiddleware, secret_key="SECRET_KEY")

setup(delivery_app)


delivery_app.include_router(auth.auth_router)
delivery_app.include_router(category.category_router)
delivery_app.include_router(courier.courier_router)
delivery_app.include_router(cantact.cantact_router)
delivery_app.include_router(product.product_router)
delivery_app.include_router(comboproduct.combo_product_router)
delivery_app.include_router(order.order_router)
delivery_app.include_router(store.store_router)
delivery_app.include_router(social_auth.social_auth_router)


if __name__ == '__main__':
    uvicorn.run(delivery_app,host='127.0.0.1')






















