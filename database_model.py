from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String,DateTime,Text,Numeric

Base = declarative_base()



class Actor(Base):

    __tablename__ = "actor"

    actor_id = Column(Integer,primary_key=True,index=True)
    first_name = Column(String(45))
    last_name = Column(String(45))
    last_update = Column(DateTime)

class Film(Base):
    __tablename__ = "film"

    film_id = Column(Integer,primary_key=True,index=True)
    title = Column(String(128))
    description = Column(Text)
    release_year =Column(Integer)
    rental_rate=Column(Numeric(4,2))
    length =Column(Integer)
    rating =Column(String(10))
    last_update= Column(DateTime)

class Category(Base):
    __tablename__ ='category'

    category_id = Column(Integer,primary_key=True,index=True)
    name=Column(Text)
    last_update = Column(DateTime)