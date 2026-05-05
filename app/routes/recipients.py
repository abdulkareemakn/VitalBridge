from fastapi import APIRouter, Depends
from app.schemas.recipient import RecipientCreate, RecipientRead
from app.db.database import get_db

import psycopg2, psycopg2.extras


router = APIRouter(prefix="/recipients", tags=["Recipients"])


@router.get("/", response_model=list[RecipientRead])
def list_recipients(db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM recipient;")
    rows = cursor.fetchall()
    return rows


@router.get("/{recipient_id}", response_model=RecipientRead)
def get_recipient(recipient_id: int, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM recipient WHERE recipient_id = %s;", (recipient_id,))
    row = cursor.fetchone()
    return row


@router.post("/", response_model=RecipientRead)
def create_recipient(recipient: RecipientCreate, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute(
        "INSERT INTO recipient (name, blood_type, cnic, age, gender, phone_number, area_id) VALUES (%s, %s, %s, %s, %s, %s, %s) RETURNING *;",
        (
            recipient.name,
            recipient.blood_type,
            recipient.cnic,
            recipient.age,
            recipient.gender,
            recipient.phone_number,
            recipient.area_id,
        ),
    )
    result = cursor.fetchone()
    db.commit()
    return result
