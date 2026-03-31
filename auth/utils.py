# This file is been set up for adding securty to our  password in our database
from passlib.context import CryptContext

# Let create a variable to store our password context 

password_context= CryptContext(schemes=["argon2"] , deprecated="auto")

# let build a function to hash our passwords

def password_hash(password:str) -> str:
    return password_context.hash(password)

# Now let verify our password 

def verify_password(plain_password:str, password_hash:str) -> bool:
    return password_context.verify(plain_password,password_hash)
