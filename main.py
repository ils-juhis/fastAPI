from fastapi import FastAPI
from typing import Optional, List
import uvicorn
import schemas
from router import blogs, users, authentication
from fastapi import status
from sqlalchemy.orm import Session
from database.database import get_db, engine
from database import model

model.Base.metadata.create_all(engine)

app = FastAPI()

@app.get('/', tags=["Practice"])
def index():
  # return index()
  return {"id": 1, "name": "Juhi"}


#path parameters
# @app.get('/blog/{id}')
# def showId(id: int):
#   return {"id": id, "name": "Juhi"}


#query parameters
@app.get('/testqueryparams', tags=["Practice"])
def getparams(page:int,  limit: int=10, sort:Optional[str]=None):
  if not limit:
    return page
  return f"{page} {limit}"


@app.post('/test', status_code=status.HTTP_201_CREATED, tags=["Practice"])
def test(request: schemas.Blog): 
  return request



app.include_router(blogs.router)
app.include_router(users.router)
app.include_router(authentication.router)

if __name__ == "__main__":
  uvicorn.run(app, host="127.0.0.1", port=9000)