#-- Active: 1774685188417@@127.0.0.1@3306@fastapi_db
# This were the file where i will do my db queries
# Create a new db with name fastapi_db

from sqlalchemy import  create_engine # to create our connection to our db 
from sqlalchemy.orm import declarative_base, sessionmaker
# Now let set up of variables for our database

MYSQL_USER = "root"
MYSQL_PASS = "rootpass"
MYSQL_HOST ="127.0.0.1" #127.0.0.1
MYSQL_PORT ="3306"
MYSQL_DATABASE ="fastapi_db" 


# Now add the database URL

DATABASE_URL=F"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASS}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}" # sO this is the format of the URL with which is mainy in the same format order as the variables

# Connection

engine = create_engine(DATABASE_URL)


# Now let created session

SessionLocal= sessionmaker(autoflush=False,autocommit=False, bind=engine)

# Now let stop our sections
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
         db.close()

#Base

Base =declarative_base()
