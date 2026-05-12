from pydantic import BaseModel

class StaffCreate(BaseModel):
    name: str
    designation: str
    phone_number: str

class StaffRead(BaseModel):
    staff_id: int
    name: str
    designation: str
    phone_number: str
