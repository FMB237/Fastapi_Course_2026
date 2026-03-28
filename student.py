# This is another crud app it will do in fastapi just for recall

from fastapi import FastAPI,status
from pydantic import BaseModel
from typing import Optional
from fastapi.exceptions import HTTPException

# Let define our json data let consider a simple Classroom

ClassRoom= [
  {
    "id":1,
    "name":"Miguel",
    "score":17,
  },
   {
    "id":2,
    "name":"Bruce",
    "score":15.5,
  },
   {
    "id":3,
    "name":"Fouenang",
    "score":19,
  },

] # So our Class have mainly 3 attributes the id,name and score which means we have 2 intergers and a single string

# Now let declay our fastapi app

app = FastAPI()

# let build our first route the the classroom

@app.get('/Class') 
def Class_room():
    return ClassRoom


#Okay now let create a post request for data creation  but first build a simple model
class Students(BaseModel):
    id:int
    name:str
    score:int

@app.post("/Class")
def add_student(student: Students):
  new_student= student.model_dump()
  ClassRoom.append(new_student)
  return ClassRoom

# Now we have create students
 #  let update them for that we need a simple model but do not update the id instent use the id as reference point for update. Br use the put method for that

class Update_Student(BaseModel):
    name:str
    score:int

@app.put('/Class/{Class_id}')
def update_student(Class_id:int,update_student:Update_Student):
    for stu in ClassRoom:
        if stu["id"]== Class_id:
            stu["name"]==update_student.name
            stu["score"] == update_student.score
            return update_student
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="studnt not found")




#Now let delete our students

@app.delete('/Class/{Class_id}')
def  delete_student(Class_id:int):
    for stu in ClassRoom:
        if stu["id"]== Class_id:
            ClassRoom.remove(stu)
            return {"message" : "Student has been delected"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="studnt not found")