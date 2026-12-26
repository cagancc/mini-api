@'
# Mini REST API & Client

A lightweight Python REST API built with **FastAPI**, accompanied by an **httpx** CLI client and automated **pytest** tests. This project demonstrates basic CRUD operations, API client integration, and automated testing.

## Tech Stack
- **FastAPI** - Web framework for building the REST API
- **Uvicorn** - ASGI server
- **httpx** - HTTP client for consuming the API
- **pytest** - Testing framework

## Project Structure
- `main.py` - FastAPI application with in-memory item storage
- `client.py` - CLI client that interacts with the API endpoints
- `test_api.py` - Automated tests using FastAPI's `TestClient`

## API Endpoints
- `GET /health` - Health check endpoint
- `POST /items` - Create a new item (`name`, `price`)
- `GET /items` - List all items
- `DELETE /items/{item_id}` - Delete an item by ID

## Setup & Installation
1. Create and activate a virtual environment:
   `python -m venv .venv`
   `.\.venv\Scripts\Activate.ps1`
2. Install dependencies:
   `pip install fastapi uvicorn httpx pytest`

## Usage
1. Start the API server:
   `python -m uvicorn main:app --reload`
   Interactive API docs will be available at `[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)`.
2. Run the CLI client in a separate terminal:
   `python client.py`
3. Run the automated tests:
   `python -m pytest`
'@ | Out-File -FilePath README.md -Encoding utf8

git add README.md
git commit -m "Expand README with project details and usage instructions"
git push
