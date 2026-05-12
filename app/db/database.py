import pymssql
from dotenv import load_dotenv
import os

load_dotenv()


def get_connection():
    return pymssql.connect(
        server=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "1433"),
        database=os.getenv("DB_NAME", "blood_bank"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )


def get_db():
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()
