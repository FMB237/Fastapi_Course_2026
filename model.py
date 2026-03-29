from sqlalchemy import Column, Integer, String
from database import Base


class Book(Base):
    __tablename__ = "library"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    price = Column(Integer, index=True)
    Publish_date = Column(String(255))


class User(Base):
    __tablename__ = "Users"

    id = Column(Integer, primary_key=True ,index=True)
    name = Column(String(255))
    email = Column(String(255))
    password= Column(String(255))