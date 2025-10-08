from fastapi import FastAPI
from routes.stock_routes import stock_router
from routes.watchlist_routes import watchlist_router

def include_routes(app):
    app.include_router(stock_router)
    app.include_router(watchlist_router)

def start_app():
    app = FastAPI(title="AI Stock Assistant Backend")
    include_routes(app)
    return app


app = start_app()