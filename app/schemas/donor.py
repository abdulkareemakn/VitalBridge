from pydantic import BaseModel


class DonorCreate(BaseModel):
    name: str
    blood_type: str
    cnic: str
    age: int
    gender: str
    phone_number: str
    area_id: int


class DonorRead(BaseModel):
    donor_id: int
    name: str
    blood_type: str
    cnic: str
    age: int
    gender: str
    phone_number: str
    area_id: int

    model_config = {"from_attributes": True}
