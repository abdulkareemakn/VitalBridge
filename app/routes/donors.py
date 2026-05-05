import psycopg2, psycopg2.extras
from fastapi import APIRouter, Depends
from app.schemas.donor import DonorCreate, DonorRead
from app.db.database import get_db


router = APIRouter(prefix="/donors", tags=["donors"])


@router.get("/", response_model=list[DonorRead])
def list_donors(db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM donor;")
    rows = cursor.fetchall()
    return rows


@router.get("/{donor_id}", response_model=DonorRead)
def get_donor(donor_id: int, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM donor WHERE donor_id = %s;", (donor_id,))
    result = cursor.fetchone()
    return result


@router.post("/", response_model=DonorRead)
def create_donor(donor: DonorCreate, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute(
        "INSERT INTO donor (name, blood_type, cnic, age, gender, phone_number, area_id) VALUES (%s, %s, %s, %s, %s, %s, %s) RETURNING *;",
        (
            donor.name,
            donor.blood_type,
            donor.cnic,
            donor.age,
            donor.gender,
            donor.phone_number,
            donor.area_id,
        ),
    )
    result = cursor.fetchone()
    db.commit()
    return result
