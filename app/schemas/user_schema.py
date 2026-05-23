from pydantic import BaseModel
from pydantic import EmailStr

class UserSignup(BaseModel):

    fullname: str

    email: EmailStr

    password: str

    role: str

class UserLogin(BaseModel):

    email: EmailStr

    password: str