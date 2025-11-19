from typing import List
from fastapi import APIRouter,Depends,status,HTTPException
from sqlalchemy.orm import Session
from database.database import get_db
import schemas
from database import model
from repository import blogs

router = APIRouter(
    prefix="/blog",
    tags=['Blogs']
)


@router.post('/blog', status_code=status.HTTP_201_CREATED)
def createBlogs(request: schemas.Blog, db: Session = Depends(get_db)): 
  return blogs.createBlogs(request, db)


@router.get('/blog', response_model=List[schemas.Blog])
def getBlogs(db: Session = Depends(get_db)): 
  return blogs.getBlogs(db)

@router.get('/blog/{id}', response_model=schemas.Blog)
def showId(id: int, db: Session = Depends(get_db)):
  return blogs.showId(id, db)

@router.delete('/blog/{id}')
def deleteBlog(id: int, db: Session = Depends(get_db)):
  return blogs.deleteBlog(id, db)


@router.put('/blog/{id}', status_code=status.HTTP_202_ACCEPTED)
def update(id:int,request:schemas.UpdateBlog, db:Session = Depends(get_db)):
  return blogs.update(id, request, db)
