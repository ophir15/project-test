from fastapi import FastAPI
from pydantic import BaseModel, Field
from uuid import uuid4
from typing import Dict, List

app = FastAPI(title="FastAPI Starter", version="0.1.0")

class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)
    in_stock: bool = True

class Item(ItemCreate):
    id: str

DB: Dict[str, Item] = {}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/items", response_model=Item, status_code=201)
def create_item(payload: ItemCreate):
    item_id = str(uuid4())
    item = Item(id=item_id, **payload.model_dump())
    DB[item_id] = item
    return item

@app.get("/items", response_model=List[Item])
def list_items():
    return list(DB.values())

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: str):
    item = DB.get(item_id)
    if not item:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Item not found")
    return item
