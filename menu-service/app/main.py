from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "menu.db"
API_PREFIX = "/api/menu"

app = FastAPI(
    title="Menu Service",
    version="2.0.0",
    description="Manages food items available for ordering with full CRUD.",
    docs_url=f"{API_PREFIX}/docs",
    openapi_url=f"{API_PREFIX}/openapi.json",
)


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


SEED_ITEMS = [
    ("Margherita Pizza", "Classic cheese pizza", 1800.00, "Pizza", 1),
    ("Chicken Burger", "Grilled chicken burger with fries", 1450.00, "Burger", 1),
    ("Veggie Wrap", "Fresh vegetable wrap", 950.00, "Wrap", 1),
    ("Chocolate Milkshake", "Cold chocolate shake", 700.00, "Beverage", 1),
    ("Pasta Alfredo", "Creamy white sauce pasta", 1600.00, "Pasta", 1),
    ("Caesar Salad", "Healthy salad with dressing", 1100.00, "Salad", 1),
]


@app.on_event("startup")
def startup():
    conn = get_conn()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS menu_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            category TEXT,
            available INTEGER NOT NULL DEFAULT 1
        )
        """
    )
    count = conn.execute("SELECT COUNT(*) FROM menu_items").fetchone()[0]
    if count == 0:
        conn.executemany(
            "INSERT INTO menu_items (name, description, price, category, available) VALUES (?, ?, ?, ?, ?)",
            SEED_ITEMS,
        )
    conn.commit()
    conn.close()


class MenuItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    category: Optional[str] = None
    available: bool = True


class MenuItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None
    available: Optional[bool] = None


@app.get(f"{API_PREFIX}/health")
def health():
    return {"service": "menu-service", "status": "healthy"}


@app.get(f"{API_PREFIX}/items")
def list_items():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM menu_items ORDER BY id").fetchall()
    conn.close()
    return [dict(r) for r in rows]


@app.get(f"{API_PREFIX}/items/{{item_id}}")
def get_item(item_id: int):
    conn = get_conn()
    row = conn.execute("SELECT * FROM menu_items WHERE id = ?", (item_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return dict(row)


@app.post(f"{API_PREFIX}/items")
def create_item(payload: MenuItemCreate):
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO menu_items (name, description, price, category, available) VALUES (?, ?, ?, ?, ?)",
        (payload.name, payload.description, payload.price, payload.category, int(payload.available)),
    )
    conn.commit()
    item_id = cur.lastrowid
    row = conn.execute("SELECT * FROM menu_items WHERE id = ?", (item_id,)).fetchone()
    conn.close()
    return {"message": "Menu item created successfully", "item": dict(row)}


@app.put(f"{API_PREFIX}/items/{{item_id}}")
def update_item(item_id: int, payload: MenuItemUpdate):
    conn = get_conn()
    existing = conn.execute("SELECT * FROM menu_items WHERE id = ?", (item_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Menu item not found")

    updated = {
        "name": payload.name if payload.name is not None else existing["name"],
        "description": payload.description if payload.description is not None else existing["description"],
        "price": payload.price if payload.price is not None else existing["price"],
        "category": payload.category if payload.category is not None else existing["category"],
        "available": int(payload.available) if payload.available is not None else existing["available"],
    }
    conn.execute(
        "UPDATE menu_items SET name = ?, description = ?, price = ?, category = ?, available = ? WHERE id = ?",
        (updated["name"], updated["description"], updated["price"], updated["category"], updated["available"], item_id),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM menu_items WHERE id = ?", (item_id,)).fetchone()
    conn.close()
    return {"message": "Menu item updated successfully", "item": dict(row)}


@app.delete(f"{API_PREFIX}/items/{{item_id}}")
def delete_item(item_id: int):
    conn = get_conn()
    existing = conn.execute("SELECT * FROM menu_items WHERE id = ?", (item_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Menu item not found")
    conn.execute("DELETE FROM menu_items WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()
    return {"message": "Menu item deleted successfully", "item_id": item_id}
