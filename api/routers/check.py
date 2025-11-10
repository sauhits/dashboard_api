import os
from fastapi import APIRouter
from utils import settings

router = APIRouter(tags=["for check api is working"])


@router.get("/")
async def read_root():
    return {"message": "ok"}


@router.get("/db-check")
async def db_check():
    return {
        "message": "DB connection info loaded",
        "db_user": settings.POSTGRES_USER,
        "db_name": settings.POSTGRES_DB,
        "supabase_url": settings.DB_URL is None,
    }
