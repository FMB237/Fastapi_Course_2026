# Let build our first fastapi app

from fastapi import FastAPI
from typing import Optional # This modules is been used for Optional attributes.

app=FastAPI()

# Let build first route in fatsapi
@app.get("/")
def read_root():
    return {"message":"Hello World i want to learn fastapi" }

@app.get("/greet/{name}")
def greet(name:str):
    return {"message": f"hello {name}"}

# let me add another route to this app
@app.get('/home')
def new_route():
    return{"message":"<h1>This is a new route </h1>"}    

# let add an interger route 
@app.get("/home/{id}")
def new_route(id:int):
    return {"message":f"The user id is {id}"}

#Let me just creaet a new endpoint for the about page and return something

@app.get("/about")
def about_route():
    return {"message": "This is the about page "}   # Fastapi is not like flask when returning informations
# Let add another endpoint for a parameter in the about name section

@app.get('/about/{name}')
def about_route(name:str,age:Optional[int]= None): # Let inser the age of the person about section
    return{"message": f"This is {name} about section and he is {age} year old"}     # To retun this into the browiser we used the follwoing commands /about/name?age=value




