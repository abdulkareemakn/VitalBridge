import datetime
from typing import Optional
from pydantic import BaseModel
from app.schemas.enums import DonationSource, DonationStatus, BloodType

class DonationCreate(BaseModel):
    donor_id: int
    blood_type: BloodType
    request_id: Optional[int] = None
    camp_id: Optional[int] = None
    donation_source: DonationSource
    date_donated: datetime.datetime
    units: int
    status: DonationStatus = DonationStatus.COMPLETED

class DonationRead(BaseModel):
    donation_id: int
    donor_id: int
    blood_type: BloodType
    request_id: Optional[int] = None
    camp_id: Optional[int] = None
    donation_source: DonationSource
    date_donated: datetime.datetime
    units: int
    status: DonationStatus
