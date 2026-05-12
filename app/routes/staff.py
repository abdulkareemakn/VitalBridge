from fastapi import APIRouter, Depends, HTTPException
from app.schemas.staff import StaffCreate, StaffRead
from app.db.database import get_db

import pymssql

router = APIRouter(prefix="/staff", tags=["Staff"])

@router.get("/", response_model=list[StaffRead])
def list_staff(db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute("SELECT * FROM staff;")
    rows = cursor.fetchall()
    return rows

@router.get("/{staff_id}", response_model=StaffRead)
def get_staff(staff_id: int, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute("SELECT * FROM staff WHERE staff_id = %s;", (staff_id,))
    row = cursor.fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Staff not found")
    return row

@router.post("/", response_model=StaffRead)
def create_staff(staff: StaffCreate, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    try:
        cursor.execute(
            "INSERT INTO staff (name, designation, phone_number) OUTPUT INSERTED.* VALUES (%s, %s, %s);",
            (staff.name, staff.designation, staff.phone_number),
        )
        result = cursor.fetchone()
        db.commit()
        return result
    except pymssql.IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Staff phone number must be unique")
