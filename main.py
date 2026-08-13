from fastapi import FastAPI
from database import engine
from routers import actors,categories,films


app =FastAPI()


app.include_router(actors.router)
app.include_router(films.router)
app.include_router(categories.router)



@app.get('/')
def default_page():
    return "Welcome to CineBase API"