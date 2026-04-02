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


Now our user has been created and save into our database 
Let create some user and article for our 2 tables using  are mainly libraries and users 
**So for Db intergration in fastapi we needed to create 3 files mainly**
1. A database.py file for our db linkage in our case we used MYsql but we could used even portgres or another db system
2. A model.py for for db models 
3. Now let only needed our project.py for creating and storing user into our db.
4. Let just now transform project.py into a simple crud 


**Now let move on to Authentification and Authenriation  with Fastapi** 
**What is Authentification ??** This is the process of verfication who is a user that is generally verifing the username and it email.So we can mainly sees that as Login 

**What is Authorization ?**
This is the process that checks if a user is been allowed to do a particular action or act.So if a user has an access to a particular service.
This can mainly be seen from what a user and an admin can do in an app.


**What and why to use JWT(Json web token)**
**JWT stands for Json web token** and it mainly a compact token send by clients in other to prove that the are 
**Token are been send with secret_keys** So that the server can verified that the have not been tampered.
**No Server-side session Usage in needed**: Means everything inside the token is been verified.


**How JWT works**
1. User logs with credentials
2. Server verified login and generates a JWT token
3. Clients include this token in the Authentication header for further requests
4. Server checks token validity before responding
5. This pattern make scalable and stateless authentification possible.


**Componnets needed for AUTH in Fastapi**
When building login and protected routes in Fastapi, we typically used : 
- **Outh2 with password and Bearer Token**
- **JWT Generator token library know as pyJWT**
- **Password hashing Libraries like passlib** So password should not be stored in db as plain text


**How OAUTH2 PASSWORD FLOW WORKS  IN FASTAPI**
Fastapi uses OAUTH2 with password and Bearer Token : 
1. The Client send useranme+password to login endpoint.
2. Server checks credentials
3. Server returns a JWT token
4. Client sends the token in an Authorization:Bearer<token> header
5. Then Fastapi check token before allowing access.

**So let create a Folder with name auth and then apply all this steps**
1. Create the file with name auth_database.py so the authentification db.
2. Also copy the create_table.py file to our auth folder and rename the new file as auth_table.py
3. Install some other dependies  that is  **pyJWT,passlib,python-josh,python-multipart,pydantic** install all the package
4. Then create a model.py for our auth system
5. Let create a file know as schema.py that will contain our pydantic that will be used for our fastapi
6. Then create  the utils.py for our password hashing 
7. Now let add the main.py where we have to mention all our fastapi concepts.
8. let Create a optional file that will not be push key.py in which we will create a random key and use it as secret
9. Run the auth_table.py first and then run the main.py
10. We are done with all the auth file now let push it to github.



**Fastapi with docker**
`How let us see how we can containarizer our fastapi app using docker 
Personally i mainly knows how dockers functions but for containizing apps i'm still not skills enoughed.
For this course the db i used and connected is already inside a docker container.
For this projects we mainly usd libraries an modules like **pymysql,sqlalchemy for handling our db**
For using docker to containaizer app we should note the version of the python modules we install on our pc for installing this dependecies when building our docker container.
My code is mainly written on linux so the usage of docker for the app containerisation will not be a big deal since it already install on my system.
So the main use of docker is to prevent developpers to say its works on me machine so with this all app are been package to work on all systems.
So it is used to prevent users to fail to install the correct libraries for a project.
With an already package app the deployment of all this on Cloud using docker is simple since i gonna have 3 containers : 
- Frontend
- Backend
- Database 
That will communicate with each others
Docker containers are been stored on docker.hub so after containarization we can pull our app inside a container and run it as local on our pc
So docker even permit to deploy apps in differcent verions.Docker prevents versions conflicts.
For building this image we used a file known as Dockefile.`
1. A Dockerfile is a file use to build a step-by-step image of our containarise app.
2. Then the docker-compose.yml this is basically using docker to build and images that will have more than one service 
- Like with docker-compose.yml we will launch our Frontend,Backend and DB into 3 differcent containers that will commnicate with eachone inside a simple docker network.
3. After building our docker-compose file we will build them for docker-compose we used commans like  **docker-compose up --build**
4. Then we will push our images to **docker.hub** for anything usage and Note docker.hub is the officially website where we can host our docker  images so that can later pull them for personal usage.
5. Then wait for the other users answers and behaviour to our project or app.

Since i already have docker install on linux i will only create an account in Docker.hub but i  think i already have an account.
Okay i just login using my github account so i want already functional for me .

Since we want to containarize our auth app we will create a Dockerfile for it inside the auth folder.
- We gonna also create **.dockerignore** which woroks like a **.gitignore** which will simply ignore  some files in to our repo
- Create a .env file for deployement and do nor forget to freeze our libraries using **pip freeze** to always used the same dependicies for our installations
- Now all the python depencies for the app are present for other installations 
- we simple gonna used the command **pip install -r requirements.txt**
- Now go back and write the instructions in our Dockerfile
- Bro when docker containrisation also modified the auth_database.py for it to be suitable for out developper using **os.getenv** variables before deployement
After the docker config and image creation we can pull this images to docker.hub for further usage of this images in some suitable projects.


This is done by using the following commands
1. Login to your docker accpunt using **docker login**
2. Tag the image **docker tag fastapi-auth:latest fmb237/fastapi-auth:latest**
3. Push the docker image to the repo i created for it
4. docker push fmb237/fastapi-auth:latest