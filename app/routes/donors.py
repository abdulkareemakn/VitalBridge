from typing import Optional
from fastapi import APIRouter, Depends, Query, HTTPException
from app.schemas.donor import DonorCreate, DonorUpdate, DonorRead
from app.schemas.enums import BloodType
from app.db.database import get_db

import pymssql


router = APIRouter(prefix="/donors", tags=["donors"])


@router.get("/", response_model=list[DonorRead])
def list_donors(db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute("SELECT * FROM donor;")
    rows = cursor.fetchall()
    return rows


@router.get("/search", response_model=list[DonorRead])
def search_eligible_donors(
    blood_type: BloodType,
    area_id: Optional[int] = None,
    db=Depends(get_db)
):
    """
    Find donors who match the requested blood type and are medically eligible to donate 
    (have not donated in the last 56 days). Optionally filter by area.
    """
    cursor = db.cursor(as_dict=True)
    
    query = """
        SELECT d.* 
        FROM donor d
        LEFT JOIN (
            SELECT donor_id, MAX(date_donated) as last_donation
            FROM donation
            GROUP BY donor_id
        ) dn ON d.donor_id = dn.donor_id
        WHERE d.blood_type = %s
        AND (dn.last_donation IS NULL OR DATEDIFF(day, dn.last_donation, GETDATE()) >= 56)
    """
    params = [blood_type]
    
    if area_id is not None:
        query += " AND d.area_id = %s"
        params.append(area_id)
        
    cursor.execute(query, tuple(params))
    return cursor.fetchall()


@router.get("/{donor_id}", response_model=DonorRead)
def get_donor(donor_id: int, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute("SELECT * FROM donor WHERE donor_id = %s;", (donor_id,))
    result = cursor.fetchone()
    return result


@router.post("/", response_model=DonorRead)
def create_donor(donor: DonorCreate, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    try:
        cursor.execute(
            "INSERT INTO donor (name, blood_type, cnic, age, gender, phone_number, area_id) OUTPUT INSERTED.* VALUES (%s, %s, %s, %s, %s, %s, %s);",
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
    except pymssql.IntegrityError as e:
        db.rollback()
        err_msg = str(e)
        if "FOREIGN KEY" in err_msg:
            raise HTTPException(status_code=400, detail="Invalid area_id provided. Area does not exist.")
        raise HTTPException(status_code=400, detail="A donor with this CNIC or Phone Number already exists.")


@router.patch("/{donor_id}", response_model=DonorRead)
def update_donor(donor_id: int, donor: DonorUpdate, db=Depends(get_db)):
    update_data = donor.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided to update")
    
    set_clauses = []
    values = []
    for key, value in update_data.items():
        set_clauses.append(f"{key} = %s")
        values.append(value)
        
    values.append(donor_id)
    set_clause_str = ", ".join(set_clauses)
    
    cursor = db.cursor(as_dict=True)
    try:
        cursor.execute(
            f"UPDATE donor SET {set_clause_str} OUTPUT INSERTED.* WHERE donor_id = %s;", 
            tuple(values)
        )
        updated_donor = cursor.fetchone()
        if not updated_donor:
            raise HTTPException(status_code=404, detail="Donor not found")
        db.commit()
        return updated_donor
    except pymssql.IntegrityError as e:
        db.rollback()
        err_msg = str(e)
        if "FOREIGN KEY" in err_msg:
            raise HTTPException(status_code=400, detail="Invalid area_id provided. Area does not exist.")
        raise HTTPException(status_code=400, detail="A donor with this CNIC or Phone Number already exists.")


@router.delete("/{donor_id}")
def delete_donor(donor_id: int, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    try:
        cursor.execute("DELETE FROM donor OUTPUT DELETED.donor_id WHERE donor_id = %s;", (donor_id,))
        deleted = cursor.fetchone()
        if not deleted:
            raise HTTPException(status_code=404, detail="Donor not found")
        db.commit()
        return {"detail": "Donor deleted successfully"}
    except pymssql.IntegrityError as e:
        db.rollback()
        raise HTTPException(
            status_code=400, 
            detail="Cannot delete donor because they have existing donations on record."
        )
