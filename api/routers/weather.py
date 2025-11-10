import os
from fastapi import APIRouter
import psycopg2
from utils import settings
from psycopg2.extras import Json

router = APIRouter()
table_create_sql = """
            create table if not exists WeatherTable(
                id serial not null,
                degree real not null,
                degreeDate date not null,
                precipitation json not null,
                precipitationDate date not null,
                primary key(id)
            );
"""
testdata_insert_sql = """
    insert into WeatherTable (
        degree,
        degreeDate,
        precipitation,
        precipitationDate,
        ) values(
            %s,%s,%s,%s
            )
"""
testdata = ("30.5", "2025-10-9", Json({"noon": 20, "afternoon": 40}), "2025-10-9")


@router.get("/weather/degrees")
async def get_weather_degrees():
    try:
        with psycopg2.connect(
            f"host=db port=5432 dbname='{settings.POSTGRES_DB}' user='{settings.POSTGRES_USER}' password='{settings.POSTGRES_PASSWORD}'"
        ) as connection:
            with connection.cursor() as cursor:
                cursor.execute(table_create_sql)  # tableがないなら作成する
                cursor.execute(testdata_insert_sql, testdata)  # testdataの挿入
                connection.commit()
        return {"message": "DB test insert ok"}
    except psycopg2.Error as e:
        return {"error": f"DB Error: {e}"}
    except Exception as e:
        return {"error": f"ILL Error: {e}"}


@router.post("/weather/degrees/{degrees}")
async def set_weather_degrees(degrees: int):
    insert_sql = """
    insert into WeatherTable (degree,precipitation,date) values(%s,%s,%s)
    """
    pass


@router.get("/weather/precipitation")
async def get_weather_precipitation():
    pass


@router.post("/weather/precipitation/{precipitation}")
async def set_weather_precipitation(precipitation: float):
    pass


def make_weather_table():
    pass
