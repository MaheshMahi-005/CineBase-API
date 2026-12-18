from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username:str
    password:str
class UserResponse(BaseModel):
    id:int
    username:str
    role:str
    model_config={"from_attributes":True}

class Token(BaseModel):
    access_token:str
    token_type:str

class ActorCreate(BaseModel):
    first_name:str
    last_name:str
class ActorResponse(BaseModel):
    actor_id:int
    first_name:str
    last_name:str
    last_update:datetime
    model_config={"from_attributes":True}

class FilmCreate(BaseModel):
    title:str
    description:str
    release_year:int
    length:int
    rating:Optional[str] = "New_Film"
class FilmResponse(BaseModel):
    film_id:int
    title:str
    description:str
    release_year:int
    length:int
    rating:str
    last_update:datetime
    model_config={"from_attributes":True}

class CategoryCreate(BaseModel):
    name:str
class CategoryResponse(BaseModel):
    category_id :int
    name:str
    last_update:datetime
    model_config={"from_attributes":True}

class FilmWithCategory(BaseModel):
    film:FilmResponse
    category:CategoryResponse
    model_config={"from_attributes":True}