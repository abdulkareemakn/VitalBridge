from fastapi import APIRouter, Depends
from app.schemas.donation import DonationCreate, DonationRead
from app.db.database import get_db

import psycopg2, psycopg2.extras


router = APIRouter(prefix="/donations", tags=["Donations"])


@router.get("/", response_model=list[DonationRead])
def list_donations(db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM donation;")
    rows = cursor.fetchall()
    return rows


@router.get("/{donation_id}", response_model=DonationRead)
def get_donation(donation_id: int, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM donation WHERE donation_id = %s;", (donation_id,))
    row = cursor.fetchone()
    return row


@router.post("/", response_model=DonationRead)
def create_donation(donation: DonationCreate, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute(
        "INSERT INTO donation (donor_id, request_id, date_donated, units, status) VALUES (%s, %s, %s, %s, %s) RETURNING *;",
        (
            donation.donor_id,
            donation.request_id,
            donation.date_donated,
            donation.units,
            donation.status,
        ),
    )
    result = cursor.fetchone()
    db.commit()
    return result
