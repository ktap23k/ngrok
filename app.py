"""FastAPI + ngrok (Docker) example."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FastAPI + ngrok (Docker)", version="1.0.0")


# ── Models ────────────────────────────────────
class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True


class Message(BaseModel):
    text: str


# ── Fake database ─────────────────────────────
items_db: dict[int, Item] = {
    1: Item(name="Laptop", price=1500.0),
    2: Item(name="Mouse", price=25.0),
}
next_id = 3


# ── Endpoints ─────────────────────────────────
@app.get("/", tags=["General"])
def root():
    return {"message": "Hello from FastAPI + ngrok (Docker)!", "docs": "/docs"}


@app.get("/items", tags=["Items"])
def list_items():
    return items_db


@app.get("/items/{item_id}", tags=["Items"])
def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]


@app.post("/items", status_code=201, tags=["Items"])
def create_item(item: Item):
    global next_id
    items_db[next_id] = item
    created_id = next_id
    next_id += 1
    return {"id": created_id, **item.model_dump()}


@app.delete("/items/{item_id}", tags=["Items"])
def delete_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
    return {"detail": f"Item {item_id} deleted"}


@app.post("/echo", tags=["Utils"])
def echo(msg: Message):
    return {"echo": msg.text}
