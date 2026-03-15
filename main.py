# Let build our first fastapi app

from fastapi import FastAPI

app=FastAPI()

# Let build first route in fatsapi
@app.get("/")
def read_root():
    return {"message":"Hello World i want to learn fastapi" }

@app.get("/greet/<name>")
def greet(name:str):
    return {"message": f"hello {name}"}

