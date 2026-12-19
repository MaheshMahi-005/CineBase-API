from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from database import get_db
from datetime import datetime
from schemas import CategoryCreate,CategoryResponse,FilmResponse
from auth import get_current_admin
import models

router = APIRouter(prefix='/categories',tags=['categories'])


@router.get('/',response_model=list[CategoryResponse])
def get_all_categories(db:Session=Depends(get_db)):
    db_category = db.query(models.Category).all()
    return db_category

@router.get('/{id}/films',response_model=list[FilmResponse])
def get_category_by_film(id:int,db:Session=Depends(get_db)):
    db_category = db.query(models.Category).filter(models.Category.category_id == id).first()
    if not db_category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'category_id:{id} not found')
    return db_category.films

@router.get('/{id}',response_model=CategoryResponse)
def get_category_by_id(id:int,db:Session=Depends(get_db)):
    db_category = db.query(models.Category).filter(models.Category.category_id == id).first()
    if not db_category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'category_id:{id} not found')
    return db_category

@router.post('/',response_model=CategoryResponse)
def create_category(category:CategoryCreate,db:Session = Depends(get_db),current_user:models.User = Depends(get_current_admin)):
    new_category = models.Category(**category.model_dump(),last_update = datetime.now())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

@router.put('/{id}',response_model=CategoryResponse)
def update_category_by_id(id:int,category:CategoryCreate,db:Session=Depends(get_db),current_user:models.User=Depends(get_current_admin)):
    db_category = db.query(models.Category).filter(models.Category.category_id == id).first()
    if not db_category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'category_id:{id} not found')
    db_category.name = category.name
    db_category.last_update=datetime.now()
    db.commit()
    db.refresh(db_category)
    return db_category

@router.delete('/{id}')
def delete_category_by_id(id:int,db:Session=Depends(get_db),current_user:models.User = Depends(get_current_admin)):
    db_category = db.query(models.Category).filter(models.Category.category_id==id).first()
    if not db_category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'category_id:{id} not found')
    db.delete(db_category)
    db.commit()
    return f'category_id:{id} deleted successfully'