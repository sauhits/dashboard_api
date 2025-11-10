import os
from fastapi import APIRouter

router = APIRouter(
    tags=["Bank"],
)


@router.get("/bank/amount")
async def get_bank_amount():
    pass


@router.post("/bank/amount/{amount}")
async def set_bank_amount(amount: float):
    pass
