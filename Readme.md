<h3> This is a fastapi Full Course Created By Claude.ai from Anthropic.This is course is been Divised into 7 modules Where i will move from zero to Hero in the learning of the mdern Python framework fastapi</h2>
<h2>What is Fastapi ??</h3>
Fastapi is define as a modern python Framsework design for building API.Here's why it's the right choice in 2026:

1. **Speed** It is the fastest python framework that pair together with Nodejs and GO
2. **Learn** It has a smaller Learning curve then django and flask
3. **Production-ready** It is been used in production companies like Microsoft,Uber and even Netflix.
4. **AI-Friendly** It is mainly easy to used when doing ML and MLops.

---
# Phase 1 :Foundations
 Let install it on like flask and django we will need to create a virtual environment i will skip that part since i already know it
But the command used are : <br>
**Create a virtual environment**
**python3 -m venv venv** 

and **pip install fastapi unicorn** for installing fastapi
Now that everything is been set up let build our first fastapi app.For that will we create a file and name it main.py

To launch the app we used the command uvicorn main:app --reload  and the app will be launch for running on port 8000 by default
The Followinf links will be avalable on our browser 
1. http://127.0.0.1:8000 for our app usage
2. http://127.0.0.1:8000/docs for the documentation
3. http://127.0.0.1:8000/redoc — alternative docs in ReDoc style 

**So with fastapi we benefict a direct api autodocumentations which permits us the understand the app directly and well and we can also modified that doc when needed**

Now let move on a create a git repo for this course
**Note:API(Application programming interface)**
---

How application function 
1. we have the frontend which is the visible part of the app the UI to which user interacts 
2. Fastapi 
3. The backend the logic behind the app
4. The database 
All this part interacts with each other using API 

Compare to Flask and Django Fastapi is mostly the best Python framework ofr building modern web AI-powered apps in 2026. with it automatic api documentation.
Fastapi app can be run using **Uvicorn**

**What is routing in Fastapi**
Routting in Fastapi means connecting the urls with a python function e.g

**app.get("/")** for handling get requests
**app.post("/")**  for handling post requests
**app.delete("/")**  for handling delect updates
**app.put("/")**  for handling put updates


**What are HTTP methods and their uses**
1. GET : to read or fetch data
2. POST : Create New data
3. PUT : Update and existing data
4. DELETE : remove data 


**What is path paramters**
path parameters let us capture data directly from the URL. to use them we generally pass {} into our urls.

To run our fastapi app we use the script **uvicorn main:app --reload** in inside our terminal

Do not forget we can test our api using our /docs in fastapi  for reading the automatic API documentations.
**To also repo let add a simple MIT license** and  note that the whole course is been already upload in the intructor repo 



# HTTP method POST
Remember post requests are been designed for Creating new data
Fastapi uses pydantic to validate data while it also relies on the jsonified library.
Let start writing our models and jsonify requests into another file call post.py


**CRUD OPERATION**
Let move on to the crud operation  for this i gonna create a file call CRUD.py
For a Crud operation we mainly have  4 steps involves
C = Create, R=Read, U=Update, D=Delete


**DataBase connection in Fastapi mainly SQLalchemy**
Sqlalchemy is a poweful python library allows us work and interact with database using raw SQL quries is also used in technologies like flasks
SQLalchemy is mainly a very flexible choice in  handling requests in python database.
We use database in Fastapi mainly become database permit to persist data and also  : 
1. Save user
2. Store application data
3. Build real world applications

With SQLalchemy **ORM(object oriented Mapper)** all of that is possible and quit easy. 
So all our objects will be store as data tables  all that from our python objects.
**ORM(object oriented Mapper)**  Let user interact with database using python instaed of SQL objects. So we define python class that we will converted into SQL by SQLAlchemy and this make code cleander and pythonic.

**Let now  create a simple file with name database.py** since the intruttors uses MYSQL we gonna use it also so i will launchde my docker container.
Create a new db with name fastapi_db then install sqlaclchemy and pymqsql modules for workinf with .


After the creation of our database model we need to create a model.py file 

When done with the creation of our db model we can now create our tables . So create a file with name **create_table.py**
Then run the program create_table.py to run our create a the table into our database

**Now let create a file with name project.py where we gonna continous and mainly finally the use of a db in Fastapi**


