from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Mini API")

class ItemIn(BaseModel):
    name: str
    price: float

class Item(ItemIn):
    id: int

items: dict[int, Item] = {}
next_id = 1

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/items", response_model=Item, status_code=201)
def create_item(item: ItemIn):
    global next_id
    created = Item(id=next_id, **item.model_dump())
    items[next_id] = created
    next_id += 1
    return created

@app.get("/items", response_model=list[Item])
def list_items():
    return list(items.values())

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Not found")
    del items[item_id]
