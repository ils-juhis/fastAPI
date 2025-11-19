from fastapi import APIRouter,Depends,status,HTTPException
from database import model


def createBlogs(request, db): 
  new_blog = model.Blog(title=request.title, body = request.body, user_id=1)
  db.add(new_blog)
  db.commit()
  db.refresh(new_blog)
  return new_blog


def getBlogs(db): 
  blogs = db.query(model.Blog).all()
  return blogs

def showId(id, db):
  blog = blogs = db.query(model.Blog).filter(model.Blog.id == id).first()
  if not blog:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with the id {id} is not available")
  return blog

def deleteBlog(id, db):
  blog = db.query(model.Blog).filter(model.Blog.id == id)

  if not blog.first():
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found")

  blog.delete(synchronize_session=False)
  db.commit()
  return 'done'


def update(id,request, db):
  blog = db.query(model.Blog).filter(model.Blog.id == id)

  if not blog.first():
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found")

  blog.update(request.model_dump(exclude_unset=True))
  db.commit()
  return 'updated'

