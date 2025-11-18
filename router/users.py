from typing import List
from fastapi import APIRouter,Depends,status,HTTPException
from sqlalchemy.orm import Session
from database.database import get_db
import schemas
from utils.hashing import Hash
from repository import users

router = APIRouter(
    prefix="/users",
    tags=['Users']
)

@router.post('/user', status_code=status.HTTP_201_CREATED)
def createUser(request: schemas.User, db: Session = Depends(get_db)):
  return users.createUser(request, db)
  

@router.get('/user/{id}', response_model=schemas.ShowUser)
def showId(id: int, db: Session = Depends(get_db)):
  return users.showId(id, db)
