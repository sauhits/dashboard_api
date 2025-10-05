import os
from fastapi import APIRouter

router = APIRouter()


@router.get("/weather/degrees")
async def get_weather_degrees():
    pass


@router.post("/weather/degrees/{degrees}")
async def set_weather_degrees(degrees: int):
    pass


@router.get("/weather/precipitation")
async def get_weather_precipitation():
    pass


@router.post("/weather/precipitation/{precipitation}")
async def set_weather_precipitation(precipitation: float):
    pass
