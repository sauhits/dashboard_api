from fastapi import FastAPI
from util import util
from backend.api.routers import weather, bank, line

app = FastAPI()
app.include_router(weather.router, tags=["Weather"])
app.include_router(bank.router, tags=["Bank"])
app.include_router(line.router, tags=["Line"])


@app.get("/")
def read_root():
    return {"status": "ok"}
