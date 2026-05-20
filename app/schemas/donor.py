from typing import Optional
import datetime
from pydantic import BaseModel
from app.schemas.enums import BloodType, Gender

class DonorCreate(BaseModel):
    name: str
    blood_type: BloodType
    cnic: str
    date_of_birth: datetime.date
    gender: Gender
    phone_number: str
    area_id: int

class DonorUpdate(BaseModel):
    name: Optional[str] = None
    blood_type: Optional[BloodType] = None
    cnic: Optional[str] = None
    date_of_birth: Optional[datetime.date] = None
    gender: Optional[Gender] = None
    phone_number: Optional[str] = None
    area_id: Optional[int] = None

class DonorRead(BaseModel):
    donor_id: int
    name: str
    blood_type: BloodType
    cnic: str
    date_of_birth: datetime.date
    gender: Gender
    phone_number: str
    area_id: int

    model_config = {"from_attributes": True}
