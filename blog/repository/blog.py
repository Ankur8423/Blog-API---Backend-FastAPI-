from sqlalchemy.orm import Session
from .. import model, schemas
from fastapi import HTTPException

def get_all(db: Session):
    blogs = db.query(model.Blog).all()
    return blogs

def create(request : schemas.Blog, db : Session):
    new_blog = model.Blog(title=request.title, body=request.body, user_id= 1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def destroy(id : int,db: Session):
    blog = db.query(model.Blog).filter(model.Blog.id == id)
    if not blog:
       raise HTTPException(status_code=404, detail=f"Blog with the id {id} is not available")
    blog.delete(synchronize_session=False)
    db.commit()
    return 'done'

def update(id :int,request: schemas.Blog, db:Session):
    blog_query = db.query(model.Blog).filter(model.Blog.id == id)

    blog = blog_query.first()
    if not blog:
        raise HTTPException(status_code=404, detail=f"Blog with id {id} not found")

    blog_query.update(
        request.model_dump(exclude_unset=True)
    )
    db.commit()
    return {"message": "updated successfully"}