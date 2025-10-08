from fastapi import APIRouter

watchlist_router = APIRouter()

@watchlist_router.get("/watchlist")
async def get_data():
    return {"message": "watchlist route working"}