from fastapi import APIRouter,Depends,HTTPException
from .. import schemas, database,model, oauth2
from typing import List
from sqlalchemy.orm import Session
from ..repository import blog

router = APIRouter(
    prefix="/blog",
    tags=['Blogs']  # instead of wrting tag in every endpoint write in here
)

@router.get('/', response_model=List[schemas.ShowBlog])
def all(db: Session = Depends(database.get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.get_all(db)

@router.post("/")
def create(request: schemas.Blog, db: Session = Depends(database.get_db)):
    return blog.create(request,db)

@router.delete('/{id}',status_code=200)
def destroy(id, db: Session = Depends(database.get_db)):
    return blog.destroy(id,db)

@router.put("/{id}")
def update(id: int, request: schemas.Blog, db: Session = Depends(database.get_db)):
    return blog.update(id,request,db)


@router.get('/{id}',status_code=200, response_model=schemas.ShowBlog) # here we have used the showblog pydantic model, and in this only title is there 
def get_blog(id,db: Session = Depends(database.get_db)):
    blog = db.query(model.Blog).filter(model.Blog.id == id).first()
    if not blog:
       raise HTTPException(status_code=404, detail=f"Blog with the id {id} is not available")
    return blog