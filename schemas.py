from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import Optional, List, Dict, Annotated
#request body

class Blog(BaseModel):
  title: str
  body: str
  # published: Optional[bool]

  class Config:
    orm_mode = True


class UpdateBlog(BaseModel):
  title: Optional[str]
  body: Optional[str]
  # published: Optional[bool]

  class Config:
    orm_mode = True

class User(BaseModel):
  name:str
  email:str
  password:str

class ShowUser(BaseModel):
  name:str
  email:str
  blogs : List[Blog] =[]
  class Config():
    orm_mode = True

class ShowBlog(BaseModel):
  title: str
  body:str
  creator: ShowUser

  class Config():
    orm_mode = True


class Login(BaseModel):
  username: str
  password:str


class Token(BaseModel):
  access_token: str
  token_type: str


class TokenData(BaseModel):
  email: Optional[str] = None



#custom datatypes and validation
class Patient(BaseModel):
  # adding description of fields
  name: str = Annotated[str, Field(..., max_length=50, description='ID of the patient', examples=['P001'])]
  email: EmailStr
  url: AnyUrl
  age: int = Field(gt=0, lt=80)
  weight : float = Field(gt=0)
  married: bool = Field(default=False)
  allergies: Optional[List[str]] = Field(max_length=5)
  contact_details: Dict[str, str]

  @field_validator('email')
  @classmethod
  def email_validator(cls, value):
    valid_domain = ['hdfc.com', 'icic.com']
    domain_name = value.split('@')[1]
    if domain_name not in valid_domain:
      raise ValueError('Not a valid domain')
    return value

  @model_validator(mode='after')
  def validate_emergency_contact(cls, model):
    if model.age >60 and 'emergency' not in model.contact_details:
      raise ValueError('Patients whose age is greater than 60 must have emergency contact')
    return model

  @computed_field
  @property
  def bmi(self) -> float:
    return self.weight/(self.height**2)