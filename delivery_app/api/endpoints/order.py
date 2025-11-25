from delivery_app.db.models import Order
from delivery_app.db.schema import OrderSchema
from delivery_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import  Depends,HTTPException,APIRouter
from typing import Optional,List


order_router =APIRouter(prefix='/order',tags=['Order'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@order_router.post('/create',response_model=OrderSchema)
async def order_create(order:OrderSchema,db:Session=Depends(get_db)):
    order_db = Order(**order.dict())
    db.add(order_db)
    db.commit()
    db.refresh(order_db)
    return order_db


@order_router.get('/',response_model=List[OrderSchema])
async def order_list(db:Session = Depends(get_db)):
    return db.query(Order).all()


@order_router.get('/{order_id}/',response_model=OrderSchema)
async def order_detail_detail(order_id:int,db:Session=Depends(get_db)):
    order_db = db.query(Order).filter(Order.id == order_id).first()


    if order_db is  None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')
    return order_db


@order_router.put('/{order_id}/',response_model=OrderSchema)
async def order_update(order_id:int,order:OrderSchema,db:Session=Depends(get_db)):
    order_db =db.query(Order).filter(Order.id == order_id).first()


    if order_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')

    for order_key,order_values in order.dict().items():
        setattr(order_db,order_key,order_values)

    db.commit()
    db.refresh(order_db)
    return order_db


@order_router.delete('/{order_id}')
async def order_delete(order_id:int,db:
                       Session = Depends(get_db)):
    order_db = db.query(Order).filter(Order.id == order_id).first()


    if order_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')


    db.delete(order_db)
    db.commit()
    return {'message':'This Order is deleted'}

