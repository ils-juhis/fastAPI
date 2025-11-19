from fastapi import FastAPI, Path, status, Query
from typing import Optional, List
import uvicorn
import schemas
from router import blogs, users, authentication
from sqlalchemy.orm import Session
from database.database import get_db, engine
from database import model
import json 
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
model.Base.metadata.create_all(engine)
print("TABLES:", model.Base.metadata.tables.keys())
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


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



# APP router
app.include_router(blogs.router)
app.include_router(users.router)
app.include_router(authentication.router)






#load JSON data
def load_data():
  with open('patients.json', 'r') as f:
    data = json.load(f)

  return data

@app.get('/view', tags=['Handle JSON'])
def view():
  data = load_data()
  return data


# Add name and description of path parameters in doc
@app.get('/patient/{patient_id}', tags=['Handle JSON'])
def view_patient(patient_id: str = Path(..., description='ID of the patient in the DB', example='P001')):
    # load all the patients
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail='Patient not found')

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description='Sort on the basis of height, weight or bmi'), order: str = Query('asc', description='sort in asc or desc order')):

    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
      raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_fields}')
    
    if order not in ['asc', 'desc']:
      raise HTTPException(status_code=400, detail='Invalid order select between asc and desc')
    
    data = load_data()
    sort_order = True if order=='desc' else False

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return sorted_data


if __name__ == "__main__":
  uvicorn.run(app, host="127.0.0.1", port=9000)