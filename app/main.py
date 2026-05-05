from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from scalar_fastapi import AgentScalarConfig, get_scalar_api_reference

from app.db.database import get_connection
from app.routes import areas, blood_camps, donations, donors, recipients, requests


@asynccontextmanager
async def lifespan(app: FastAPI):
    sql = Path("schema.sql").read_text()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(sql)
    conn.commit()
    conn.close()
    yield


app = FastAPI(
    title="Blood Bank",
    description="A simple blood bank API",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(donors.router)
app.include_router(areas.router)
app.include_router(recipients.router)
app.include_router(requests.router)
app.include_router(blood_camps.router)
app.include_router(donations.router)


@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url="/openapi.json",
        agent=AgentScalarConfig(disabled=True),
        hide_download_button=True,
    )


@app.get("/")
async def get_root():
    return {"message": "hello, world"}
