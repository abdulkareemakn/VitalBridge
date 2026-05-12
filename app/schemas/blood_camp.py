import datetime
from pydantic import BaseModel


class BloodCampCreate(BaseModel):
    name: str
    date: datetime.datetime
    area_id: int
    manager_id: int


class BloodCampRead(BaseModel):
    camp_id: int
    name: str
    date: datetime.datetime
    area_id: int
    manager_id: int
