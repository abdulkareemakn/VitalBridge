from fastapi import APIRouter, Depends, HTTPException
from app.schemas.donation import DonationCreate, DonationRead
from app.db.database import get_db
from app.schemas.enums import DonationSource, RequestStatus

import pymssql


router = APIRouter(prefix="/donations", tags=["Donations"])


@router.get("/", response_model=list[DonationRead])
def list_donations(db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute("SELECT * FROM donation;")
    rows = cursor.fetchall()
    return rows


@router.get("/{donation_id}", response_model=DonationRead)
def get_donation(donation_id: int, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute("SELECT * FROM donation WHERE donation_id = %s;", (donation_id,))
    row = cursor.fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Donation not found")
    return row


@router.post("/", response_model=DonationRead)
def create_donation(donation: DonationCreate, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    
    # 1. Enforce the 56-day rule
    cursor.execute(
        """
        SELECT DATEDIFF(day, MAX(date_donated), %s) as days_since
        FROM donation
        WHERE donor_id = %s;
        """,
        (donation.date_donated, donation.donor_id)
    )
    row = cursor.fetchone()
    if row and row["days_since"] is not None:
        if row["days_since"] < 56:
            raise HTTPException(
                status_code=400,
                detail=f"Donor must wait at least 56 days between donations. Last donation was {row['days_since']} days ago."
            )

    # 2. Insert the donation
    cursor.execute(
        "INSERT INTO donation (donor_id, request_id, camp_id, donation_source, date_donated, units, status) OUTPUT INSERTED.* VALUES (%s, %s, %s, %s, %s, %s, %s);",
        (
            donation.donor_id,
            donation.request_id,
            donation.camp_id,
            donation.donation_source,
            donation.date_donated,
            donation.units,
            donation.status,
        ),
    )
    result = cursor.fetchone()

    # 3. Check if request is fulfilled
    if donation.donation_source == DonationSource.REQUEST and donation.request_id is not None:
        cursor.execute(
            """
            SELECT 
                br.units as required_units,
                COALESCE(SUM(d.units), 0) as donated_units
            FROM blood_request br
            LEFT JOIN donation d ON br.request_id = d.request_id
            WHERE br.request_id = %s
            GROUP BY br.units;
            """,
            (donation.request_id,)
        )
        req_data = cursor.fetchone()
        
        if req_data and req_data["donated_units"] >= req_data["required_units"]:
            cursor.execute(
                "UPDATE blood_request SET status = %s WHERE request_id = %s;",
                (RequestStatus.FULFILLED, donation.request_id)
            )

    db.commit()
    return result
