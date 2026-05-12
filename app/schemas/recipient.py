from pydantic import BaseModel
from app.schemas.enums import BloodType, Gender

class RecipientCreate(BaseModel):
    name: str
    blood_type: BloodType
    cnic: str
    age: int
    gender: Gender
    phone_number: str
    area_id: int

class RecipientRead(BaseModel):
    recipient_id: int
    name: str
    blood_type: BloodType
    cnic: str
    age: int
    gender: Gender
    phone_number: str
    area_id: int
