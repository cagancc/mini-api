from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

def test_create_list_delete_item():
    created = client.post("/items", json={"name": "Pen", "price": 10.5})
    assert created.status_code == 201
    item_id = created.json()["id"]

    listed = client.get("/items")
    assert listed.status_code == 200
    assert any(i["id"] == item_id for i in listed.json())

    deleted = client.delete(f"/items/{item_id}")
    assert deleted.status_code == 204
