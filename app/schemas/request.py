import datetime
from typing import Optional
from pydantic import BaseModel
from app.schemas.enums import RequestStatus, UrgencyLevel, BloodType

class RequestCreate(BaseModel):
    recipient_id: int
    blood_type: BloodType
    date_requested: datetime.datetime
    urgency: UrgencyLevel
    units: int
    status: RequestStatus = RequestStatus.PENDING

class RequestUpdate(BaseModel):
    urgency: Optional[UrgencyLevel] = None
    units: Optional[int] = None
    status: Optional[RequestStatus] = None

class RequestRead(BaseModel):
    request_id: int
    recipient_id: int
    blood_type: BloodType
    date_requested: datetime.datetime
    urgency: UrgencyLevel
    units: int
    status: RequestStatus
