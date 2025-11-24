from pydantic import BaseModel, ConfigDict
from typing import List
class Blog(BaseModel):
    title: str
    body: str
    model_config = ConfigDict(from_attributes=True)
    
class ShowUser(BaseModel):
    name : str
    email: str    
    blogs : List[Blog]
    model_config = ConfigDict(from_attributes=True)

class ShowBlog(BaseModel):
    title: str
    creator: ShowUser
    model_config = ConfigDict(from_attributes=True)
        
    #if the aabove class dont work, then the below code
    # model_config = ConfigDict(from_attributes=True)
    
class User(BaseModel):
    name : str
    email: str
    password : str
    model_config = ConfigDict(from_attributes=True)
    

class login(BaseModel):
    username : str
    password : str
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str
    #model_config = ConfigDict(from_attributes=True)
    
class TokenData(BaseModel):
    email: str | None = None
    #model_config = ConfigDict(from_attributes=True)