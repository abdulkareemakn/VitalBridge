from fastapi import APIRouter, Depends
from app.schemas.request import RequestCreate, RequestRead
from app.db.database import get_db

import psycopg2, psycopg2.extras


router = APIRouter(prefix="/requests", tags=["Blood Requests"])


@router.get("/", response_model=list[RequestRead])
def list_requests(db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM request;")
    rows = cursor.fetchall()
    return rows


@router.get("/{request_id}", response_model=RequestRead)
def get_request(request_id: int, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM request WHERE request_id = %s;", (request_id,))
    row = cursor.fetchone()
    return row


@router.post("/", response_model=RequestRead)
def create_request(request: RequestCreate, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute(
        "INSERT INTO request (recipient_id, blood_type, date_requested, urgency, units, status) VALUES (%s, %s, %s, %s) RETURNING *;",
        (
            request.recipient_id,
            request.blood_type,
            request.date_requested,
            request.urgency,
            request.units,
            request.status,
        ),
    )
    result = cursor.fetchone()
    db.commit()
    return result
