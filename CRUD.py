#This file aminly main up for building our crud app
# For a Crud operation we mainly have  4 steps involves
# C = Create, R=Read, U=Update, D=Delete

from fastapi import FastAPI,status
from fastapi.exceptions import HTTPException
from typing import Optional
from pydantic import BaseModel


# Let suppose we have a list of books and inside them in the form of Json data

library=[
   {"id":1,
   "title":"Fast-api for beginners",
   "price":200,
   "Publish_date":"12-2012-25",
   },
  {"id":2,
   "title":"The Rust programming language",
   "price":240,
   "Publish_date":"08-2017-21",
   },
   {"id":3,
   "title":"Programming in Golang",
   "price":260,
   "Publish_date":"16-2018-22",
   }

] 
 # Now we have our json data 

app = FastAPI()





@app.get('/')
def index():
    return{"Message":"Welcome to my first Fastapi Crud"}

# Now let just create a simple Model for an app user


# Now let create a route for our app books


@app.get("/books")
def books():
    return library# Now that the book paramter should not have the same name of the route 

class Books(BaseModel):
    id:int
    title:str
    price:int
    Publish_date:str

@app.get('/books/{book_id}')
def get_books(book_id:int):
    for book in library:
        if book["id"] == book_id: # We find the books 
              return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Books not found")       
# Now have our list of books now let try add some additional data in to it using the post method

# Now let create our db model as refercence from the characteristics of a book inside our library.


@app.post('/books')
def add_to_books(Books:Books):
   new_book= Books.model_dump()
   library.append(new_book)
   return new_book



# Let look how to update our data  so let create a new class model for that

class BooksUpdate(BaseModel):
    title:str # we update the info but not the id
    price:int
    Publish_date:str

@app.put("/books/{book_id}")
def update_book(book_id:int, books_update: BooksUpdate):
    for book in library:
        if book["id"]==book_id:
            book["title"] == books_update.title
            book["price"] == books_update.price
            book["Publish_date"] == books_update.Publish_date
            return books_update
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")



# Now let see how can delete a book in our library # I almost forget to 

@app.delete('/books/{book_id}')
def delete_book(book_id:int):
    for book in library:
        if book["id"] == book_id:
            library.remove(book)
            return {"message":"Book delected"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")        





# We this we have completed our crud operations




'''
class User(BaseModel):
    username:str
    email:str
    password:str

# Now let create a simple user routes

@app.post('/create_user')
def  create_user(user:User):
    return{
      "username":user.username,
      "email": user.email,
      "password":user.password
    }
# We are done we the user creations    '''