# In this file i will do more of Fastapi

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional


app= FastAPI()


@app.get('/')
def index():
    return {"message" : "This is home page"}

@app.get('/contact/')
def contact_route():
    return{'message':"This is the contact page"}

@app.get('/contact/{name}')
def contact_route_name(name:str):
    return{"message": f"Always contact {name} is the one managing"}



# Now let add some class models


class Student(BaseModel):  #Now let  initiase all the variables we have to keep into this model this is minly trhe used of classes and contructors in python
    name:str
    age:int
    roll:int
    # We just gave a student 3 attributs now let build our routes

@app.post("/create_students") 
def create_students(student:Student): # We pass our class so that the student should be created from class constructor
    return {
        "name":student.name,
        "age":student.age,
        "roll":student.roll
    } # Then simply move on to the /docs and view how the api we build functions

# Let me just now try to create an app user
# Let create our class model

class User(BaseModel):
    Firstname:str
    Lastname:str
    age:int
    email:str

@app.post("/create_user")
def create_user(user:User):
    return{
        "Firstname":user.Firstname,
        "Lastname":user.Lastname,
        "age":user.age,
        "email":user.email
    }