from pydantic import BaseModel,EmailStr

# let set up the schema for new users

class UserCreation(BaseModel):
    username:str
    email: EmailStr
    password:str
    role:str

# Let set up the class for userlogin

class UserLogin(BaseModel):  
    username:str
    password:str 