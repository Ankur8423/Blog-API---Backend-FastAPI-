from fastapi import APIRouter,Depends,HTTPException
from .. import schemas, database,model
from typing import List
from sqlalchemy.orm import Session
from ..hashing import Hash

router = APIRouter(
    prefix='/user',
    tags=['Users']
)


get_db = database.get_db

@router.post('/')
def create_user(request: schemas.User, db: Session = Depends(database.get_db)):
    # new_user = model.User(**request.model_dump())
    new_user = model.User(name = request.name, email = request.email, password = Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
    
# only want to show name and email

@router.post('/',response_model=schemas.ShowUser)
def create_user(request: schemas.User, db: Session = Depends(database.get_db)):
    # new_user = model.User(**request.model_dump())
    new_user = model.User(name = request.name, email = request.email, password = Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/{id}',status_code=200, response_model=schemas.ShowUser) # here we have used the showblog pydantic model, and in this only title is there 
def get_blog(id,db: Session = Depends(get_db)):
    User = db.query(model.User).filter(model.User.id == id).first()
    if not User:
       raise HTTPException(status_code=404, detail=f"User with the id {id} is not available")
    return User
