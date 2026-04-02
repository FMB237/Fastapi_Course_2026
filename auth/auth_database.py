from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os
"""
MYSQL_USER = "root"
MYSQL_PASS = "rootpass"
MYSQL_HOST = "127.0.0.1"
MYSQL_PORT = "3306"
MYSQL_DATABASE = "fastapi_db"
"""
# Use environment variables - MYSQL_HOST should be the MySQL container name
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASS = os.getenv("MYSQL_PASS", "rootpass")
MYSQL_HOST = os.getenv("MYSQL_HOST", "127.0.0.1")  # Default to 'mysql' container name
MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "fastapi_db")


DATABASE_URL = (
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASS}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"

)

engine = create_engine(DATABASE_URL, 
            echo=True,
            pool_pre_ping= True
            )

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

Base = declarative_base()
