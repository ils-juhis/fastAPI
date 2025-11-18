from fastapi import APIRouter,Depends,status,HTTPException
from database import model
from utils.hashing import Hash

def createUser(request, db):
  user = model.User(name = request.name, email = request.email, password =Hash.bcrypt(request.password))
  db.add(user)
  db.commit()
  db.refresh(user)
  return user

def showId(id, db):
  user = db.query(model.User).filter(model.User.id == id).first()
  if not user:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with the id {id} is not available")
  return user
