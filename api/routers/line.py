import os
from fastapi import APIRouter

router = APIRouter()


@router.get("/line/speed")
async def get_line_speed():
    pass


@router.post("/line/speed/{speed}")
async def set_line_speed(speed: float):
    pass
