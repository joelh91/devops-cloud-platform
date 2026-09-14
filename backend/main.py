import os

import psycopg
from psycopg.rows import dict_row
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Service(BaseModel):
    name: str
    url: str


def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        dbname=os.getenv("DB_NAME", "devopsdb"),
        user=os.getenv("DB_USER", "devops"),
        password=os.getenv("DB_PASSWORD", "devops123"),
        port=os.getenv("DB_PORT", "5432"),
        row_factory=dict_row
    )


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/services")
def get_services():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, url, status FROM services ORDER BY id"
            )

            services = cursor.fetchall()

    return {"services": services}


@app.post("/services")
def add_service(service: Service):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO services (name, url, status)
                VALUES (%s, %s, %s)
                RETURNING id, name, url, status
                """,
                (service.name, service.url, "up")
            )

            new_service = cursor.fetchone()

        conn.commit()

    return new_service
