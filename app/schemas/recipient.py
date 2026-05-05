from pydantic import BaseModel


class RecipientCreate(BaseModel):
    name: str
    blood_type: str
    cnic: str
    age: int
    gender: str
    phone_number: str
    area_id: int


class RecipientRead(BaseModel):
    recipient_id: int
    name: str
    blood_type: str
    cnic: str
    age: int
    gender: str
    phone_number: str
    area_id: int
