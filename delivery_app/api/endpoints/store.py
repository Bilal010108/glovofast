from unicodedata import category

from delivery_app.db.models import Store
from delivery_app.db.schema import StoreSchema
from delivery_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import  Depends,HTTPException,APIRouter
from typing import Optional,List


store_router =APIRouter(prefix='/store',tags=['Store'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@store_router.post('/create',response_model=StoreSchema)
async def store_create(store:StoreSchema,db:Session=Depends(get_db)):
    stor_db = Store(**store.dict())
    db.add(stor_db)
    db.commit()
    db.refresh(stor_db)
    return stor_db


@store_router.get('/',response_model=List[StoreSchema])
async def store_list(db:Session = Depends(get_db)):
    return db.query(Store).all()


@store_router.get('/{store_id}/',response_model=StoreSchema)
async def stor_detail(store_id:int,db:Session=Depends(get_db)):
    store = db.query(Store).filter(Store.id == store_id).first()


    if store is  None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')
    return store


@store_router.put('/{store_id}/',response_model=StoreSchema)
async def store_update(store_id:int,store:StoreSchema,db:Session=Depends(get_db)):
    store_db =db.query(Store).filter(Store.id == store_id).first()


    if store_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')


    for store_key,store_values in store.dict().items():
        setattr(store_db,store_key,store_values)


    db.commit()
    db.refresh(store_db)
    return store_db


@store_router.delete('/{store_id}')
async def store_delete(store_id:int,db:
                       Session = Depends(get_db)):
    store_db = db.query(Store).filter(Store.id == store_id).first()


    if store_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')


    db.delete(store_db)
    db.commit()
    return {'message':'This Store is deleted'}


