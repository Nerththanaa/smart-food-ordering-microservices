from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "users.db"
API_PREFIX = "/api/users"

app = FastAPI(
    title="User Service",
    version="2.0.0",
    description="Handles customer registration, login, and user profile management with full CRUD.",
    docs_url=f"{API_PREFIX}/docs",
    openapi_url=f"{API_PREFIX}/openapi.json",
)


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.on_event("startup")
def startup():
    conn = get_conn()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            phone TEXT
        )
        """
    )
    conn.commit()
    conn.close()


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: Optional[str] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    phone: Optional[str] = None


@app.get(f"{API_PREFIX}/health")
def health():
    return {"service": "user-service", "status": "healthy"}


@app.get(f"{API_PREFIX}")
def list_users():
    conn = get_conn()
    rows = conn.execute("SELECT id, name, email, phone FROM users ORDER BY id").fetchall()
    conn.close()
    return [dict(row) for row in rows]


@app.post(f"{API_PREFIX}/register")
def register_user(payload: UserCreate):
    conn = get_conn()
    try:
        cur = conn.execute(
            "INSERT INTO users (name, email, password, phone) VALUES (?, ?, ?, ?)",
            (payload.name, payload.email, payload.password, payload.phone),
        )
        conn.commit()
        user_id = cur.lastrowid
        row = conn.execute(
            "SELECT id, name, email, phone FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(status_code=400, detail="Email already registered")
    conn.close()
    return {"message": "User registered successfully", "user": dict(row)}


@app.post(f"{API_PREFIX}/login")
def login(payload: LoginRequest):
    conn = get_conn()
    row = conn.execute(
        "SELECT id, name, email, phone FROM users WHERE email = ? AND password = ?",
        (payload.email, payload.password),
    ).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return {"message": "Login successful", "user": dict(row)}


@app.get(f"{API_PREFIX}/{{user_id}}")
def get_user(user_id: int):
    conn = get_conn()
    row = conn.execute(
        "SELECT id, name, email, phone FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="User not found")
    return dict(row)


@app.put(f"{API_PREFIX}/{{user_id}}")
def update_user(user_id: int, payload: UserUpdate):
    conn = get_conn()
    existing = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="User not found")

    updated_name = payload.name if payload.name is not None else existing["name"]
    updated_email = payload.email if payload.email is not None else existing["email"]
    updated_password = payload.password if payload.password is not None else existing["password"]
    updated_phone = payload.phone if payload.phone is not None else existing["phone"]

    try:
        conn.execute(
            "UPDATE users SET name = ?, email = ?, password = ?, phone = ? WHERE id = ?",
            (updated_name, updated_email, updated_password, updated_phone, user_id),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(status_code=400, detail="Email already registered")

    row = conn.execute(
        "SELECT id, name, email, phone FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()
    conn.close()
    return {"message": "User updated successfully", "user": dict(row)}


@app.delete(f"{API_PREFIX}/{{user_id}}")
def delete_user(user_id: int):
    conn = get_conn()
    existing = conn.execute("SELECT id, name, email, phone FROM users WHERE id = ?", (user_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="User not found")
    conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
    return {"message": "User deleted successfully", "user": dict(existing)}
