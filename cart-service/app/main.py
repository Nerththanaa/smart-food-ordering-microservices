from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, conint, confloat
from typing import Optional, Literal
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "cart.db"
API_PREFIX = "/api/cart"

app = FastAPI(
    title="Cart Service",
    version="2.0.0",
    description="Keeps selected food items before checkout with CRUD support for carts and cart items.",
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
        CREATE TABLE IF NOT EXISTS carts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'active'
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS cart_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cart_id INTEGER NOT NULL,
            item_id INTEGER NOT NULL,
            item_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


class CartCreate(BaseModel):
    user_id: int


class CartUpdate(BaseModel):
    status: Literal["active", "checked_out", "cancelled"]


class CartItemCreate(BaseModel):
    item_id: int
    item_name: str
    quantity: conint(ge=1)
    unit_price: confloat(gt=0)


class CartItemUpdate(BaseModel):
    item_name: Optional[str] = None
    quantity: Optional[conint(ge=1)] = None
    unit_price: Optional[confloat(gt=0)] = None


@app.get(f"{API_PREFIX}/health")
def health():
    return {"service": "cart-service", "status": "healthy"}


@app.get(f"{API_PREFIX}")
def list_carts():
    conn = get_conn()
    carts = conn.execute("SELECT * FROM carts ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(cart) for cart in carts]


@app.get(f"{API_PREFIX}/user/{{user_id}}")
def get_carts_by_user(user_id: int):
    conn = get_conn()
    carts = conn.execute(
        "SELECT * FROM carts WHERE user_id = ? ORDER BY id DESC",
        (user_id,),
    ).fetchall()
    conn.close()
    return [dict(cart) for cart in carts]


@app.post(f"{API_PREFIX}")
def create_cart(payload: CartCreate):
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO carts (user_id, status) VALUES (?, 'active')",
        (payload.user_id,),
    )
    conn.commit()
    cart_id = cur.lastrowid
    cart = conn.execute("SELECT * FROM carts WHERE id = ?", (cart_id,)).fetchone()
    conn.close()
    return {"message": "Cart created successfully", "cart": dict(cart)}


@app.get(f"{API_PREFIX}/{{cart_id}}")
def view_cart(cart_id: int):
    conn = get_conn()
    cart = conn.execute("SELECT * FROM carts WHERE id = ?", (cart_id,)).fetchone()
    if not cart:
        conn.close()
        raise HTTPException(status_code=404, detail="Cart not found")
    items = conn.execute(
        "SELECT item_id, item_name, quantity, unit_price FROM cart_items WHERE cart_id = ?",
        (cart_id,),
    ).fetchall()
    conn.close()

    item_list = [dict(r) for r in items]
    total = sum(i["quantity"] * i["unit_price"] for i in item_list)
    return {
        "cart_id": cart_id,
        "user_id": cart["user_id"],
        "status": cart["status"],
        "items": item_list,
        "total_amount": round(total, 2),
    }


@app.put(f"{API_PREFIX}/{{cart_id}}")
def update_cart(cart_id: int, payload: CartUpdate):
    conn = get_conn()
    existing = conn.execute("SELECT * FROM carts WHERE id = ?", (cart_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Cart not found")
    conn.execute("UPDATE carts SET status = ? WHERE id = ?", (payload.status, cart_id))
    conn.commit()
    updated = conn.execute("SELECT * FROM carts WHERE id = ?", (cart_id,)).fetchone()
    conn.close()
    return {"message": "Cart updated successfully", "cart": dict(updated)}


@app.delete(f"{API_PREFIX}/{{cart_id}}")
def delete_cart(cart_id: int):
    conn = get_conn()
    existing = conn.execute("SELECT * FROM carts WHERE id = ?", (cart_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Cart not found")
    conn.execute("DELETE FROM cart_items WHERE cart_id = ?", (cart_id,))
    conn.execute("DELETE FROM carts WHERE id = ?", (cart_id,))
    conn.commit()
    conn.close()
    return {"message": "Cart deleted successfully", "cart_id": cart_id}


@app.post(f"{API_PREFIX}/{{cart_id}}/items")
def add_item(cart_id: int, payload: CartItemCreate):
    conn = get_conn()
    cart = conn.execute("SELECT * FROM carts WHERE id = ?", (cart_id,)).fetchone()
    if not cart:
        conn.close()
        raise HTTPException(status_code=404, detail="Cart not found")
    if cart["status"] != "active":
        conn.close()
        raise HTTPException(status_code=400, detail="Cart is not active")

    existing_item = conn.execute(
        "SELECT * FROM cart_items WHERE cart_id = ? AND item_id = ?",
        (cart_id, payload.item_id),
    ).fetchone()

    if existing_item:
        new_quantity = existing_item["quantity"] + payload.quantity
        conn.execute(
            "UPDATE cart_items SET item_name = ?, quantity = ?, unit_price = ? WHERE cart_id = ? AND item_id = ?",
            (payload.item_name, new_quantity, payload.unit_price, cart_id, payload.item_id),
        )
    else:
        conn.execute(
            "INSERT INTO cart_items (cart_id, item_id, item_name, quantity, unit_price) VALUES (?, ?, ?, ?, ?)",
            (cart_id, payload.item_id, payload.item_name, payload.quantity, payload.unit_price),
        )
    conn.commit()
    row = conn.execute(
        "SELECT item_id, item_name, quantity, unit_price FROM cart_items WHERE cart_id = ? AND item_id = ?",
        (cart_id, payload.item_id),
    ).fetchone()
    conn.close()
    return {"message": "Item saved in cart successfully", "item": dict(row), "cart_id": cart_id}


@app.put(f"{API_PREFIX}/{{cart_id}}/items/{{item_id}}")
def update_item(cart_id: int, item_id: int, payload: CartItemUpdate):
    conn = get_conn()
    existing = conn.execute(
        "SELECT * FROM cart_items WHERE cart_id = ? AND item_id = ?",
        (cart_id, item_id),
    ).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Item not found in cart")

    updated_name = payload.item_name if payload.item_name is not None else existing["item_name"]
    updated_quantity = payload.quantity if payload.quantity is not None else existing["quantity"]
    updated_price = payload.unit_price if payload.unit_price is not None else existing["unit_price"]

    conn.execute(
        "UPDATE cart_items SET item_name = ?, quantity = ?, unit_price = ? WHERE cart_id = ? AND item_id = ?",
        (updated_name, updated_quantity, updated_price, cart_id, item_id),
    )
    conn.commit()
    row = conn.execute(
        "SELECT item_id, item_name, quantity, unit_price FROM cart_items WHERE cart_id = ? AND item_id = ?",
        (cart_id, item_id),
    ).fetchone()
    conn.close()
    return {"message": "Cart item updated successfully", "item": dict(row), "cart_id": cart_id}


@app.delete(f"{API_PREFIX}/{{cart_id}}/items/{{item_id}}")
def remove_item(cart_id: int, item_id: int):
    conn = get_conn()
    cur = conn.execute("DELETE FROM cart_items WHERE cart_id = ? AND item_id = ?", (cart_id, item_id))
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Item not found in cart")
    return {"message": "Item removed from cart", "cart_id": cart_id, "item_id": item_id}


@app.delete(f"{API_PREFIX}/{{cart_id}}/clear")
def clear_cart(cart_id: int):
    conn = get_conn()
    cart = conn.execute("SELECT * FROM carts WHERE id = ?", (cart_id,)).fetchone()
    if not cart:
        conn.close()
        raise HTTPException(status_code=404, detail="Cart not found")
    conn.execute("DELETE FROM cart_items WHERE cart_id = ?", (cart_id,))
    conn.execute("UPDATE carts SET status = 'checked_out' WHERE id = ?", (cart_id,))
    conn.commit()
    conn.close()
    return {"message": "Cart cleared after checkout", "cart_id": cart_id}
