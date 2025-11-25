from unicodedata import category

from delivery_app.db.models import ComboProduct
from delivery_app.db.schema import ComboProductSchema
from delivery_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import  Depends,HTTPException,APIRouter
from typing import Optional,List


combo_product_router =APIRouter(prefix='/combo_product',tags=['ComboProduct'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@combo_product_router.get('/',response_model=List[ComboProductSchema])
async def combo_product_list(db:Session = Depends(get_db)):
    return db.query(ComboProduct).all()


@combo_product_router.get('/{combo_product_id}/',response_model=ComboProductSchema)
async def combo_product_detail(combo_product_id:int,db:Session=Depends(get_db)):
    combo_product_db = db.query(ComboProduct).filter(ComboProduct.id == combo_product_id).first()


    if combo_product_db is  None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')
    return combo_product_db


@combo_product_router.put('/{combo_product_id}/',response_model=ComboProductSchema)
async def combo_product_update(combo_product_id:int,combo_product:ComboProductSchema,db:Session=Depends(get_db)):
    combo_product_db =db.query(ComboProduct).filter(ComboProduct.id == combo_product_id).first()


    if combo_product_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')


    for combo_product_key,combo_product_values in combo_product.dict().items():
        setattr(combo_product_db,combo_product_key,combo_product_values)


    db.commit()
    db.refresh(combo_product_db)
    return combo_product_db


@combo_product_router.delete('/{product_id}')
async def combo_product_delete(combo_product_id:int,db:
                       Session = Depends(get_db)):
    combo_product_db = db.query(ComboProduct).filter(ComboProduct.id == combo_product_id).first()


    if combo_product_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')


    db.delete(combo_product_db)
    db.commit()
    return {'message':'This ComboProduct is deleted'}
