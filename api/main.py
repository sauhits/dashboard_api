from fastapi import FastAPI
from routers import weather, bank, line, check

app = FastAPI(
    title="生活情報管理API",
    description="FastAPI,Docker,supabaseを用いた情報管理APIサーバ",
    version="0.1",
)
app.include_router(check.router)
app.include_router(weather.router)
app.include_router(bank.router)
app.include_router(line.router)
