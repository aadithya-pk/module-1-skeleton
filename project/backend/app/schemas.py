from pydantic import BaseModel

class UserCreate(BaseModel):

    email: str

    full_name: str

    phone: str

    password: str

class UserLogin(BaseModel):

    email: str

    password: str