from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine
import models
from routers import auth_routes,actors,categories,films


app =FastAPI()
models.Base.metadata.create_all(bind=engine)


origins =["http://localhost:5173/"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(auth_routes.router)
app.include_router(actors.router)
app.include_router(films.router)
app.include_router(categories.router)



@app.get('/')
def default_page():
    return "Welcome to CineBase API"