"""REST API: принимает запросы и вызывает методы класса Shop."""
import sys
import json
import os
from pathlib import Path
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, StrictInt
from shop import Shop, ShopError
DEFAULT_CONFIG = Path(__file__).parent / "examples" / "config.json"
class ReservationIn(BaseModel):
    """Тело запроса на создание резерва."""
    id: str = Field(pattern=r"^[A-Za-z0-9_-]+$")
    sku: str
    quantity: StrictInt
def create_app():
    config_path = os.environ.get("APP_CONFIG", DEFAULT_CONFIG)
    with open(config_path, encoding="utf-8") as file:
        config = json.load(file)
    shop = Shop(config["stock"])
    app = FastAPI()
    @app.exception_handler(ShopError)
    async def handle_shop_error(request: Request, error: ShopError):
        return JSONResponse(status_code=error.status, content={"detail": error.code})
    @app.post("/reservations", status_code=201)
    async def create_reservation(body: ReservationIn):
        shop.reserve(body.id, body.sku, body.quantity)
        return {"id": body.id}
    @app.delete("/reservations/{reservation_id}", status_code=204)
    async def cancel_reservation(reservation_id: str):
        shop.cancel(reservation_id)
        return Response(status_code=204)
    @app.get("/state")
    async def get_state():
        return shop.state()
    return app
app = create_app()

