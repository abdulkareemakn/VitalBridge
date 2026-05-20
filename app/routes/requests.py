from fastapi import APIRouter, Depends, HTTPException
from app.schemas.request import RequestCreate, RequestUpdate, RequestRead
from app.schemas.enums import RequestStatus
from app.db.database import get_db

import psycopg2


router = APIRouter(prefix="/requests", tags=["Blood Requests"])


@router.get("/", response_model=list[RequestRead])
def list_requests(db=Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM blood_request;")
    rows = cursor.fetchall()
    return rows


@router.get("/pending", response_model=list[RequestRead])
def list_pending_requests(db=Depends(get_db)):
    """Get all requests that currently need attention (Pending status)."""
    cursor = db.cursor()
    cursor.execute("SELECT * FROM blood_request WHERE status = %s;", (RequestStatus.PENDING,))
    return cursor.fetchall()


@router.get("/{request_id}", response_model=RequestRead)
def get_request(request_id: int, db=Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM blood_request WHERE request_id = %s;", (request_id,))
    row = cursor.fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Request not found")
    return row


@router.post("/", response_model=RequestRead)
def create_request(request: RequestCreate, db=Depends(get_db)):
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO blood_request (recipient_id, date_requested, urgency, units, status) VALUES (%s, %s, %s, %s, %s) RETURNING *;",
        (
            request.recipient_id,
            request.date_requested,
            request.urgency,
            request.units,
            request.status,
        ),
    )
    result = cursor.fetchone()
    db.commit()
    return result

@router.patch("/{request_id}", response_model=RequestRead)
def update_request(request_id: int, req_update: RequestUpdate, db=Depends(get_db)):
    update_data = req_update.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided to update")
    
    set_clauses = []
    values = []
    for key, value in update_data.items():
        set_clauses.append(f"{key} = %s")
        values.append(value)
        
    values.append(request_id)
    set_clause_str = ", ".join(set_clauses)
    
    cursor = db.cursor()
    cursor.execute(
        f"UPDATE blood_request SET {set_clause_str} WHERE request_id = %s RETURNING *;", 
        tuple(values)
    )
    updated_request = cursor.fetchone()
    if not updated_request:
        raise HTTPException(status_code=404, detail="Request not found")
    db.commit()
    return updated_request

@router.delete("/{request_id}")
def delete_request(request_id: int, db=Depends(get_db)):
    cursor = db.cursor()
    try:
        cursor.execute("DELETE FROM blood_request WHERE request_id = %s RETURNING request_id;", (request_id,))
        deleted = cursor.fetchone()
        if not deleted:
            raise HTTPException(status_code=404, detail="Request not found")
        db.commit()
        return {"detail": "Request deleted successfully"}
    except psycopg2.IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400, 
            detail="Cannot delete this request because it has linked donations."
        )
