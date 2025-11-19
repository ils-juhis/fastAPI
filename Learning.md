Reference : https://www.youtube.com/watch?v=7t2alSnE2-I

Virtual ENV
--> A virtual environment (or virtualenv) in Python is an isolated environment that allows you to:
--> Keep project-specific dependencies separate from global Python packages.
--> Avoid version conflicts between different projects.

1. Create a virtual environment
    python -m venv myenv
2. Activate the environment
    myenv\Scripts\activate
3. Deactivate when done
    deactivate




FAST API
pip3 install fastapi
pip3 install uvicorn


--> TO install all requirements of requirements.txt file
pip3 install -r requirements.txt

-- run server:
uvicorn main:app --reload

-- another way of running server
1. import uvicorn
2. if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9000)
3. run main.py file

--> create route
--> path parameters
--> query params

--> Pydantic
  -- datatypes
  -- custom datatypes
  -- custom validation using Field
  -- Add description in it
  -- field_validator
  -- model_validator: apply validation based on other field values
  -- computed_field: create new fields
  -- serilization

--> documentation  
    --  go to /docs route --> create swagger document
    --  go to /redoc route --> create redoc document

--> Request body --> using pydantic model

--> Database connection
   - sqlite  used for performing raw query in sqlite
   - mysql-connector-python  used for performing raw query in MySQL
   - sqlalchemy:  ORM / Toolkit
      SQLAlchemy is NOT a database.
      It is a Python library used to talk to databases.
      Acts like a middle layer between Python and databases: SQLite, MySQL, PostgreSQL, Oracle, SQL Server
      Lets you write Python code instead of raw SQL.

--> Make connection
--> create modal/tables
--> Add response code
--> Exception
--> Response model
--> doc tags
--> Add name and description of path and query parameters in doc
--> Relationship in schemas: Relationship is used to define how two ORM-mapped models are related to each other. It does not create a database column by itself—instead, it tells SQLAlchemy how to load related objects and manage associations across tables.
--> API routers: Make sure router has __init__.py
--> repository: controllers
--> JWT token
--> python-jose → for JWT encoding/decoding
--> enable handling of Form, File, or UploadFile inputs, you need to install python-multipart.
--> request.model_dump(exclude_unset=True): model instance to dict
--> deploy on deta


--> How to load json data

--> add middleware in app

--> Join in sqlalchemy
  Example
    post = db.query(models.Post, func.count(models.Vote.post_id).label("votes"))
      .join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True)
      .group_by(models.Post.id)
      .filter(models.Post.id == id).
      first()


--> database migration: 
  Inbuild fastAPI does not provide anything to migrate out model changes to the database unlike Django
  Alembic is a lightweight database migration tool for usage with the SQLAlchemy in Fast API
  Steps:
  1. pip install alembic
  2. alembic init alembic
  3. In env.py set 
      from database import model
      target_metadata = model.Base.metadata
  4. In alembic.ini, set 
      sqlalchemy.url = sqlite:///./blog.db
  5. run
      alembic revision --autogenerate -m "Message"
      alembic upgrade head
