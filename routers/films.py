from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from database import get_db
from datetime import datetime
from schemas import FilmCreate,FilmResponse,FilmWithCategory,CategoryResponse
import models


router = APIRouter(prefix='/films',tags=['films'])



#getting films
@router.get("/",response_model=list[FilmResponse])
def get_all_films(db:Session = Depends(get_db)):
    db_films = db.query(models.Film).all()
    return db_films

@router.get("/search",response_model=list[FilmResponse])
def search_film( title:str | None=None,category:str | None=None,db:Session=Depends(get_db)):
    query=db.query(models.Film)
    if title:
        query = query.filter(models.Film.title.ilike(f'%{title}%'))
    if category:
        query = query.join(models.Film.categories).filter(models.Category.name.ilike(f'%{category}%'))
    return query.all()

@router.get('/film_categories',response_model=list[FilmWithCategory])
def get_film_categories(db:Session=Depends(get_db)):
    films = db.query(models.Film).all()
    film_categories = []
    for film in films:
        for category in film.categories:
            film_categories.append(FilmWithCategory(film=film,category=category))
    return film_categories

@router.get('/{id}/categories',response_model=list[CategoryResponse])
def get_film_categories_by_id(id:int,db:Session=Depends(get_db)):
    db_film_category=db.query(models.Film).filter(models.Film.film_id == id).first()
    if not db_film_category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'id:{id} not found')
    return db_film_category.categories

@router.get('/{id}',response_model=FilmResponse)
def get_film_by_id(id:int,db:Session = Depends(get_db)):
    db_film= db.query(models.Film).filter(models.Film.film_id == id).first()
    if not db_film:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'{id} not found')
    return db_film

@router.post('/',status_code=status.HTTP_201_CREATED,response_model=FilmResponse)
def add_film(film:FilmCreate,db:Session = Depends(get_db)):
    new_film= models.Film(**film.model_dump(),last_update=datetime.now())
    db.add(new_film)
    db.commit()
    db.refresh(new_film)
    return new_film

@router.put('/{id}',response_model=FilmResponse)
def update_film(id:int,film:FilmCreate,db:Session=Depends(get_db)):
    db_film = db.query(models.Film).filter(models.Film.film_id == id).first()
    if not db_film:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"{id} not found")
    db_film.title = film.title
    db_film.description=film.description
    db_film.release_year=film.release_year
    db_film.length=film.length
    db_film.rating=film.rating
    db_film.last_update = datetime.now()
    db.commit()
    db.refresh(db_film)
    return db_film

@router.delete('/{id}')
def delete_film_by_id(id:int,db:Session = Depends(get_db)):
    db_film = db.query(models.Film).filter(models.Film.film_id == id).first()
    if not db_film:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'{id} not found to delete')
    db.delete(db_film)
    db.commit()
    return f'{id} deleted successfully'