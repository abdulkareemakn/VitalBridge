import datetime
from pydantic import BaseModel


class RequestCreate(BaseModel):
    recipient_id: int
    blood_type: str
    date_requested: datetime.datetime
    urgency: str
    units: int
    status: str


class RequestRead(BaseModel):
    request_id: int
    recipient_id: int
    blood_type: str
    date_requested: datetime.datetime
    urgency: str
    units: int
    status: str
