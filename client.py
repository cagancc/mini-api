import httpx

BASE_URL = "http://127.0.0.1:8000"

def main():
    with httpx.Client(base_url=BASE_URL, timeout=5.0) as client:
        print("Health:", client.get("/health").json())
        created = client.post("/items", json={"name": "Notebook", "price": 45.0})
        created.raise_for_status()
        item = created.json()
        print("Created:", item)
        print("List:", client.get("/items").json())
        deleted = client.delete(f"/items/{item['id']}")
        print("Delete status:", deleted.status_code)

if __name__ == "__main__":
    main()
