from fastapi import APIRouter
from yfinance import Ticker

stock_router = APIRouter()

@stock_router.get("/")
async def get_stock_data():
    return {"message": "Stock route working"}