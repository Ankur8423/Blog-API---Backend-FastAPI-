from fastapi import FastAPI
from streamlit import status
# status, Response
from . import model# correct import
from .database import engine
# from . import hashing
# from blog.hashing import Hash

from .routers import blog
from .routers import user
from .routers import authentication
app = FastAPI()


model.Base.metadata.create_all(bind=engine)    # create the database tables

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
    #------All in routers
# @app.post("/blog",tags=['blogs'])
# def create_blog(blog: schemas.Blog, db: Session = Depends(get_db)):
#     new_blog = model.Blog(title=blog.title, body=blog.body)
#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)
#     return new_blog

# @app.get('/blog',tags=['blogs'])
# def get_blogs(db: Session = Depends(get_db),tags=['blogs']):
#     blogs = db.query(model.Blog).all()
#     return blogs

# @app.delete('/blog/{id}',status_code=200,tags=['blogs'])
# def destroy(id, db: Session = Depends(get_db)):
#     blog = db.query(model.Blog).filter(model.Blog.id == id)
#     if not blog:
#        raise HTTPException(status_code=404, detail=f"Blog with the id {id} is not available")
#     blog.delete(synchronize_session=False)
#     db.commit()
#     return 'done'

# @app.put("/blog/{id}",tags=['blogs'])
# def update(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
#     blog_query = db.query(model.Blog).filter(model.Blog.id == id)

#     blog = blog_query.first()
#     if not blog:
#         raise HTTPException(status_code=404, detail=f"Blog with id {id} not found")

#     blog_query.update(request.model_dump())
#     db.commit()
#     return {"message": "updated successfully"}



# @app.get('/blog/{id}',status_code=200, response_model=schemas.ShowBlog,tags=['blogs']) # here we have used the showblog pydantic model, and in this only title is there 
# def get_blog(id,db: Session = Depends(get_db)):
#     blog = db.query(model.Blog).filter(model.Blog.id == id).first()
#     if not blog:
#        raise HTTPException(status_code=404, detail=f"Blog with the id {id} is not available")
#     return blog
 

####################################################################################################
###################################################################################################

# @app.post('/user',tags=['User'])
# def create_user(request: schemas.User, db: Session = Depends(get_db)):
#     # new_user = model.User(**request.model_dump())
#     new_user = model.User(name = request.name, email = request.email, password = Hash.bcrypt(request.password))
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user
    
# # only want to show name and email

# @app.post('/user',response_model=schemas.ShowUser,tags=['User'])
# def create_user(request: schemas.User, db: Session = Depends(get_db)):
#     # new_user = model.User(**request.model_dump())
#     new_user = model.User(name = request.name, email = request.email, password = Hash.bcrypt(request.password))
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# @app.get('/user/{id}',status_code=200, response_model=schemas.ShowUser,tags=['User']) # here we have used the showblog pydantic model, and in this only title is there 
# def get_blog(id,db: Session = Depends(get_db)):
#     User = db.query(model.User).filter(model.User.id == id).first()
#     if not User:
#        raise HTTPException(status_code=404, detail=f"User with the id {id} is not available")
#     return User
