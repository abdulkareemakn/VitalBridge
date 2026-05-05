from fastapi import APIRouter, Depends
from app.schemas.area import AreaCreate, AreaRead
from app.db.database import get_db

import psycopg2
import psycopg2.extras


router = APIRouter(prefix="/areas", tags=["areas"])


@router.get(
    "/",
    response_model=list[AreaRead],
    summary="List all areas",
    description="Retrieve a list of all areas in the system.",
)
def list_areas(db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM area;")
    rows = cursor.fetchall()
    return rows


@router.get("/{area_id}", response_model=AreaRead)
def get_area(area_id: int, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute("SELECT * FROM area WHERE area_id = %s;", (area_id,))
    row = cursor.fetchone()
    return row


@router.post("/", response_model=AreaRead)
def create_area(area: AreaCreate, db=Depends(get_db)):
    cursor = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute(
        "INSERT INTO area (name) VALUES (%s) RETURNING *;",
        (area.name,),
    )
    result = cursor.fetchone()
    db.commit()
    return result
