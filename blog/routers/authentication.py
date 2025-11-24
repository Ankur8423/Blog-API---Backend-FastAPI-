from fastapi import APIRouter, Depends, HTTPException
from ..hashing import Hash
from fastapi.security import OAuth2PasswordRequestForm
from .. import auth_token, schemas, database , model
from sqlalchemy.orm import Session

router = APIRouter(
    tags=['Authentication']
)

@router.post("/login")
def login(request:OAuth2PasswordRequestForm = Depends(), db : Session = Depends(database.get_db)):
    user = db.query(model.User).filter(model.User.email == request.username).first()
    if not user:
        return HTTPException(status_code=404, detail=f"Invalid credantials")
    
    if not Hash.verify(request.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect password")

    access_token = auth_token.create_access_token(data={"sub": user.email})
    return {"access_token" :access_token, "token_type":"bearer"}

    # generate JWT token and return it