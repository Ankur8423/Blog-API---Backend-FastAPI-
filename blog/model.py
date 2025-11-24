from sqlalchemy import Column, Integer, String, Boolean,ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Blog(Base): # extend the Base class from database.py
    __tablename__ = 'blogs'  # specify the table name in the database
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    body = Column(String, index=True)
    
    #building relationship
    user_id = Column(Integer, ForeignKey('User.id'))
    creator = relationship("User" ,back_populates="blogs")
    
class User(Base):
    __tablename__ = 'User'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    password = Column(String)

    blogs = relationship("Blog", back_populates="creator")