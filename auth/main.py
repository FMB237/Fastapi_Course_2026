from datetime import datetime, timedelta

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import auth_model
import schemas
import utils
from auth_database import get_db


SECRET_KEY = "qhEIdbt4YMSolYD5lYHf36hNtRKPW1Fr9Cws2kIGg7U"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRED_MINUTES = 30


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRED_MINUTES)
    to_encode.update({"exp": expire})
    encode_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encode_jwt


app = FastAPI()


@app.post("/signup", status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.UserCreation, db: Session = Depends(get_db)):
    existing_user = (
        db.query(auth_model.User)
        .filter(
            (auth_model.User.username == user.username)
            | (auth_model.User.email == user.email)
        )
        .first()
    )
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already exists",
        )

    hash_pass = utils.password_hash(user.password)

    new_user = auth_model.User(
        username=user.username,
        email=user.email,
        password_hash=hash_pass,
        role=user.role,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
        "role": new_user.role,
    }


@app.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user = (
        db.query(auth_model.User)
        .filter(auth_model.User.username == form_data.username)
        .first()
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    if not utils.verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    token_data = {"sub": user.username, "role": user.role}
    token = create_access_token(token_data)
    return {"access_token": token, "token_type": "bearer"}
