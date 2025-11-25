from unicodedata import category

from delivery_app.db.models import Cantact
from delivery_app.db.schema import CantactSchema
from delivery_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import  Depends,HTTPException,APIRouter
from typing import Optional,List


cantact_router =APIRouter(prefix='/cantact',tags=['Cantact'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()





@cantact_router.post('/',response_model=CantactSchema)
async def cantact_create(cantact:CantactSchema,db:Session=Depends(get_db)):
    cantact_db = Cantact(**cantact.dict())


    db.add(cantact_db)
    db.commit()
    db.refresh(cantact_db)
    return cantact_db


@cantact_router.get('/',response_model=List[CantactSchema])
async def cantact_list(db:Session = Depends(get_db)):
    return db.query(Cantact).all()


@cantact_router.get('/{cantact_id}/',response_model=CantactSchema)
async def cantact_detail(cantact_id:int,db:Session=Depends(get_db)):
    cantact = db.query(Cantact).filter(Cantact.id == cantact_id).first()

    if cantact is  None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')
    return cantact


@cantact_router.put('/{cantact_id}/',response_model=CantactSchema)
async def cantact_update(cantact_id:int,store:CantactSchema,db:Session=Depends(get_db)):
    cantact_db =db.query(Cantact).filter(Cantact.id == cantact_id).first()


    if cantact_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')


    for store_key,store_values in store.dict().items():
        setattr(cantact_db,store_key,store_values)


    db.commit()
    db.refresh(cantact_db)
    return cantact_db



@cantact_router.delete('/{cantact_id}')
async def cantact_delete(cantact_id:int,db:
                       Session = Depends(get_db)):
    cantact_db = db.query(Cantact).filter(Cantact.id == cantact_id).first()


    if cantact_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')


    db.delete(cantact_db)
    db.commit()
    return {'message':'This Cantact is deleted'}
