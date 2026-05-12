from fastapi import APIRouter, Depends
from app.schemas.blood_camp import BloodCampCreate, BloodCampRead
from app.db.database import get_db


router = APIRouter(prefix="/camps", tags=["Blood Camps"])


@router.get("/", response_model=list[BloodCampRead])
def list_blood_camps(db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute("SELECT * FROM blood_camp;")
    rows = cursor.fetchall()
    return rows


@router.get("/{camp_id}", response_model=BloodCampRead)
def get_blood_camp(camp_id: int, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute("SELECT * FROM blood_camp WHERE camp_id = %s;", (camp_id,))
    row = cursor.fetchone()
    return row


@router.post("/", response_model=BloodCampRead)
def create_blood_camp(camp: BloodCampCreate, db=Depends(get_db)):
    cursor = db.cursor(as_dict=True)
    cursor.execute(
        "INSERT INTO blood_camp (name, date, area_id, manager_id) OUTPUT INSERTED.* VALUES (%s, %s, %s, %s);",
        (camp.name, camp.date, camp.area_id, camp.manager_id),
    )
    result = cursor.fetchone()
    db.commit()
    return result
