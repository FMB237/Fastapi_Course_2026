# This is the file where we gonna 

from fastapi import FastAPI,Depends
from pydantic import BaseModel
from database import get_db,engine
from sqlalchemy.orm import Session
import model

app =FastAPI()

# So in this we are creating our api so let create our class 
# Let used the api for a user inforamtions

class User(BaseModel):
    id:int
    name:str
    email:str
    password:str
# Now let start building our crud since we have a db we can just create for the model using post request

'''
@app.get('/user')
def view_users():
    return{"message":" These are the users"}

@app.post('/user')
def create_user(user: User, db:Session = Depends(get_db)):
    new_user=model.User(id=user.id,name=user.name,email=user.email,password=user.password)
    db.add(new_user)
    db.commit
    db.refresh(new_user)
    return new_user
'''   

# Let try with library now

class BookStore(BaseModel):
    id:int
    title:str
    price:int
    Publish_date:str

@app.post('/books')
def create_user(book: BookStore, db:Session = Depends(get_db)):
    new_book=model.Book(id=book.id,title=book.title,price=book.price, Publish_date=book.Publish_date)
    db.add(new_book)
    db.commit
    db.refresh(new_book)
    return new_book