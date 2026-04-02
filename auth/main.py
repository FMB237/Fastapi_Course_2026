from datetime import datetime, timedelta
import os

#import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError, jwt

from auth import auth_model
from auth import schemas
from auth import utils
from auth.auth_database import get_db


SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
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


# Now let us pass the data from our  token  for that let create a simple function
Oauth2_Scheme = OAuth2PasswordBearer(tokenUrl="login")
def get_current_user(token: str=Depends(Oauth2_Scheme)):  # Then import Oauthtopassword bearer
    credentail_expression=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Data could not validate credentials",
        headers={"WWW-Authenticate":"Bearer"},
    )

    try:
        payload= jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username :str =payload.get("sub")
        role:str = payload.get("role")
        if username is None or role is None:
            raise credentail_expression

    except JWTError:
        raise credentail_expression

    return {"username": username,"role":role}

    # Add a link to protect the user if connected so this is will be protected route 

@app.get('/protected')
def protected_route(current_user:dict = Depends(get_current_user)):
      return {"message":f"{current_user['username']} | You accessed a protected route"}

      

    # Now define a role checker 
def require_roles(allowed_roles:list[str]):
    def role_checker(current_user:dict=Depends(get_current_user)):
           user_role= current_user.get('role')
           if user_role not in allowed_roles:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not enough permission")

                 
           return current_user
    return role_checker


# Now let create the endpoint to viw our user
@app.get('/profile')
def profile(current_user:dict = Depends(require_roles(["user","admin"]))):
    return {"message":f"Profile of {current_user['username']} ({current_user['role']})"}

# Let add users dashboards
@app.get('/user/dashboard')
def  user_dashboard(current_user:dict = Depends(require_roles(["user"]))):
    return {"message" : "Welcome User"}

# Now let add this for the admin 
@app.get('/admin/dashboard')
def  user_dashboard(current_user:dict = Depends(require_roles(["admin"]))):
    return {"message" : "Welcome Admin"}