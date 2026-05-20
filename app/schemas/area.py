from pydantic import BaseModel
from typing import Literal

class AreaCreate(BaseModel):
    name: str
    city: str
    province: Literal['Punjab', 'Sindh', 'Khyber Pakhtunkhwa', 'Balochistan', 'Gilgit-Baltistan', 'Azad Jammu & Kashmir', 'Islamabad Capital Territory']

class AreaRead(BaseModel):
    area_id: int
    name: str
    city: str
    province: str
