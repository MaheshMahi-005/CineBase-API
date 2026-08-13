from fastapi import FastAPI,Depends,HTTPException,status,Query
from sqlalchemy.orm import Session
from database import get_db
from datetime import datetime
from typing import Optional
from schemas import ActorCreate,ActorResponse,FilmCreate,FilmResponse,CategoryCreate,CategoryResponse
import models

app =FastAPI()

@app.get('/')
def default_page():
    return "Welcome to CineBase API"

#reading the data from the database
@app.get("/actors",response_model=list[ActorResponse])
def get_actors(db:Session = Depends(get_db)):
    db_actors = db.query(models.Actor).all()
    return db_actors  

#getting an actors by name,either first_name or last_name
@app.get("/actors/search",response_model=list[ActorResponse])
def get_actor_by_name(first_name:str | None = None,
                            last_name:str | None =None,
                            db:Session = Depends(get_db)
                     ):
    query = db.query(models.Actor)
    if first_name:
        query = query.filter(models.Actor.first_name.ilike(f'%{first_name}%'))
    if last_name:
        query = query.filter(models.Actor.last_name.ilike(f'%{last_name}%'))
    return query.all()

#getting an actor by id
@app.get("/actors/{id}",response_model=ActorResponse)
def get_actors_id(id:int,db:Session = Depends(get_db)):
    db_actor = db.query(models.Actor).filter(models.Actor.actor_id == id).first()
    if not db_actor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'actor_id:{id} not found')
    return db_actor

#adding the actor
@app.post("/actors",response_model=ActorResponse)
def create_actor(actor:ActorCreate,db:Session = Depends(get_db)):
    new_actor = models.Actor(**actor.model_dump(),last_update=datetime.now())
    db.add(new_actor)
    db.commit()
    db.refresh(new_actor)
    return new_actor


#updating the actor with id
@app.put("/actors/{id}",response_model=ActorResponse)
def update_actor(id:int,actor:ActorCreate,db:Session = Depends(get_db)):
    db_actor = db.query(models.Actor).filter(models.Actor.actor_id == id).first()
    if not db_actor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'{id} not found')
    db_actor.first_name = actor.first_name
    db_actor.last_name = actor.last_name
    db_actor.last_update = datetime.now()
    db.commit()
    db.refresh(db_actor)
    return db_actor

#deleting the actor by id
@app.delete("/actors/{id}")
def delete_actor(id:int,db:Session = Depends(get_db)):
    db_actor = db.query(models.Actor).filter(models.Actor.actor_id == id).first()
    if not db_actor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'{id} not found')
    db.delete(db_actor)
    db.commit()
    return f"{id} was Deleted"

#getting films
@app.get("/films",response_model=list[FilmResponse])
def get_all_films(db:Session = Depends(get_db)):
    db_films = db.query(models.Film).all()
    return db_films

@app.get("/films/search",response_model=list[FilmResponse])
def search_film( title:str |None=None,db:Session=Depends(get_db)):
    query=db.query(models.Film)
    if title:
        query = query.filter(models.Film.title.ilike(f'%{title}%'))
    return query.all()

@app.get('/films/{id}',response_model=FilmResponse)
def get_film_by_id(id:int,db:Session = Depends(get_db)):
    db_film= db.query(models.Film).filter(models.Film.film_id == id).first()
    if not db_film:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'{id} not found')
    return db_film

@app.post('/films',status_code=status.HTTP_201_CREATED,response_model=FilmResponse)
def add_film(film:FilmCreate,db:Session = Depends(get_db)):
    new_film= models.Film(**film.model_dump(),last_update=datetime.now())
    db.add(new_film)
    db.commit()
    db.refresh(new_film)
    return new_film

@app.put('/films/{id}',response_model=FilmResponse)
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

@app.delete('/films/{id}')
def delete_film_by_id(id:int,db:Session = Depends(get_db)):
    db_film = db.query(models.Film).filter(models.Film.film_id == id).first()
    if not db_film:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'{id} not found to delete')
    db.delete(db_film)
    db.commit()
    return f'{id} deleted successfully'