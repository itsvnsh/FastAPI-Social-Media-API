from datetime import datetime
from pydantic import BaseModel, EmailStr, conint
from typing import Optional

from sqlalchemy import true


class UserCreate(BaseModel):
    email:EmailStr
    password:str

class UserOut(BaseModel):
    id:int 
    email:EmailStr
    created_at:datetime

    class Config:
        from_attributes=True
    
class UserLogin(BaseModel):
    email:EmailStr
    password:str

class token(BaseModel):
    access_token:str
    token_type:str

class token_data(BaseModel):
    id: Optional[str] = None
    



class PostBase(BaseModel):
    title:str
    content:str
    published:bool=True

class Postcreate(PostBase):
    pass

class Post(BaseModel):
    id:int
    title:str
    content:str
    published:bool=True 
    created_at:datetime
    owner_id:int
    owner:UserOut

    class Config:
        from_attributes=True

class PostOut(BaseModel):
    Post:Post
    votes:int

    class Config:
        from_attributes=True

class Vote(BaseModel):
    post_id:int
    dir:conint(le=1)



    
