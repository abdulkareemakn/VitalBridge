from pydantic import BaseModel


class AreaCreate(BaseModel):
    name: str


class AreaRead(BaseModel):
    area_id: int
    name: str
