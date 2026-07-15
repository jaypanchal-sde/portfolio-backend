from pydantic import BaseModel,EmailStr


class ContactRequest(BaseModel):
    name:str
    email:EmailStr
    service: str
    message: str