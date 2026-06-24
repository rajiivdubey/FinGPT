from pydantic import BaseModel, EmailStr
from passlib.context import CryptContext

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    mobile_number: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def get_password_hash(password: str):
    return pwd_context.hash(password)

def verify_password(
        plain_password: str,
        hashed_password: str
):
    return pwd_context.verify(
        plain_password,
        hashed_password
    )