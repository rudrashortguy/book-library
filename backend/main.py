"""
Personal book library tracker
"""

from fastapi import FastAPI
import import datetime
import json
import io
import base64
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="book-library", description="Personal book library tracker")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "book-library"}


@app.get("/api/info")
async def info():
    return {"name": "book-library", "description": "Personal book library tracker"}
