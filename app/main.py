from email.policy import default
from pdb import post_mortem
from typing import Optional
from warnings import deprecated
from fastapi import Response,HTTPException
from fastapi import FastAPI
from fastapi.params import Body
from  pydantic import BaseModel
from fastapi import Depends  
from sqlalchemy.orm import Session
from . import models
from .database import engine,get_db
from .routers import post, user, auth,vote
from fastapi.middleware.cors import CORSMiddleware

# models.Base.metadata.create_all(bind=engine)


app=FastAPI()

origins=["*"] ##privide list of links 
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],

)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)


my_posts=[
            {
                "title":"title of post 1 ",
                "content":"content of post 1",
                "id":1 
            },

            {
                "title":"favorite food",
                "content":"I love Pizza",
                "id":2
            }
        ]
def findpost(id):
    for p in my_posts:
        if p['id']==id:
            return p

@app.get("/")
def root():
    return {"message": "Welcome to my api !! "}





