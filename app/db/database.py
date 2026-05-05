import psycopg2
import psycopg2.extras

from dotenv import load_dotenv

import os

load_dotenv()


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )


def get_db():
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()
