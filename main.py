from fastapi import FastAPI,Depends,HTTPException,status,Query
from sqlalchemy.orm import Session
from database import get_db
from datetime import datetime
from models import ActorCreate,ActorResponse 
import database_model

app =FastAPI()

#reading the data from the database
@app.get("/actors",response_model=list[ActorResponse])
def get_actors(db:Session = Depends(get_db)):
    db_actors = db.query(database_model.Actor).all()
    return db_actors  

#getting an actor by id
@app.get("/actors/{id}",response_model=ActorResponse)
def get_actors_id(id:int,db:Session = Depends(get_db)):
    db_actor = db.query(database_model.Actor).filter(database_model.Actor.actor_id == id).first()
    if not db_actor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'actor_id:{id} not found')
    return db_actor


#getting an actors by first-name
@app.get("/actors/first_name/{name}",response_model=list[ActorResponse])
def get_actor_by_first_name(name : str,db:Session = Depends(get_db)):
    db_actor = db.query(database_model.Actor).filter(database_model.Actor.first_name == name).all()
    if not db_actor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'first_name:{name} not found')
    return db_actor
    
#printing all the actors with last-name
@app.get("/actors/last_name/{name}",response_model=list[ActorResponse])
def get_actor_by_last_name(name:str, db: Session = Depends(get_db)):
    actor = db.query(database_model.Actor).filter(database_model.Actor.last_name == name).all()
    if not actor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'last_name-{name} not found')
    return actor


#adding the actor
@app.post("/actors",response_model=ActorResponse)
def create_actor(actor:ActorCreate,db:Session = Depends(get_db)):
    new_actor = database_model.Actor(**actor.model_dump(),last_update=datetime.now())
    db.add(new_actor)
    db.commit()
    db.refresh(new_actor)
    return new_actor


#updating the actor with id
@app.put("/actors/{id}",response_model=ActorResponse)
def update_actor(id:int,actor:ActorCreate,db:Session = Depends(get_db)):
    db_actor = db.query(database_model.Actor).filter(database_model.Actor.actor_id == id).first()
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
    db_actor = db.query(database_model.Actor).filter(database_model.Actor.actor_id == id).first()
    if not db_actor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'{id} not found')
    db.delete(db_actor)
    db.commit()
    return f"{id} was Deleted"