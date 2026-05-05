import datetime
from pydantic import BaseModel


class DonationCreate(BaseModel):
    donor_id: int
    request_id: int
    date_donated: datetime.datetime
    units: int
    status: str


class DonationRead(BaseModel):
    donation_id: int
    donor_id: int
    request_id: int
    date_donated: datetime.datetime
    units: int
    status: str
