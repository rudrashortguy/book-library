# book-library

Personal book library tracker

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, sqlalchemy, aiosqlite, pydantic, pillow, python-multipart

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t book-library .
docker run -p 8000:8000 book-library
```
