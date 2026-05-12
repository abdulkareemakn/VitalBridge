from typing import Optional
from pydantic import BaseModel
from app.schemas.enums import BloodType, Gender

class DonorCreate(BaseModel):
    name: str
    blood_type: BloodType
    cnic: str
    age: int
    gender: Gender
    phone_number: str
    area_id: int

class DonorUpdate(BaseModel):
    name: Optional[str] = None
    blood_type: Optional[BloodType] = None
    cnic: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[Gender] = None
    phone_number: Optional[str] = None
    area_id: Optional[int] = None

class DonorRead(BaseModel):
    donor_id: int
    name: str
    blood_type: BloodType
    cnic: str
    age: int
    gender: Gender
    phone_number: str
    area_id: int

    model_config = {"from_attributes": True}
