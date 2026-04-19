from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, conint, confloat
from typing import List, Literal, Optional
import sqlite3
from pathlib import Path
import os
import httpx

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "orders.db"
API_PREFIX = "/api/orders"
CART_SERVICE_URL = os.getenv("CART_SERVICE_URL", "http://localhost:8003")

app = FastAPI(
    title="Order Service",
    version="2.0.0",
    description="Creates confirmed orders from cart contents and tracks order status with full CRUD.",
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
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            cart_id INTEGER NOT NULL,
            total_amount REAL NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            item_id INTEGER NOT NULL,
            item_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


class CheckoutItem(BaseModel):
    item_id: int
    item_name: str
    quantity: conint(ge=1)
    unit_price: confloat(gt=0)


class CheckoutRequest(BaseModel):
    user_id: int
    cart_id: int
    items: List[CheckoutItem]


class OrderUpdate(BaseModel):
    user_id: Optional[int] = None
    cart_id: Optional[int] = None
    status: Optional[Literal["Pending", "Preparing", "Out for Delivery", "Delivered", "Cancelled"]] = None


@app.get(f"{API_PREFIX}/health")
def health():
    return {"service": "order-service", "status": "healthy"}


@app.get(f"{API_PREFIX}")
def list_orders():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]


@app.post(f"{API_PREFIX}/checkout")
async def checkout(payload: CheckoutRequest):
    if not payload.items:
        raise HTTPException(status_code=400, detail="Order must contain at least one item")

    total = round(sum(i.quantity * i.unit_price for i in payload.items), 2)

    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO orders (user_id, cart_id, total_amount, status) VALUES (?, ?, ?, ?)",
        (payload.user_id, payload.cart_id, total, "Pending"),
    )
    order_id = cur.lastrowid
    for item in payload.items:
        conn.execute(
            "INSERT INTO order_items (order_id, item_id, item_name, quantity, unit_price) VALUES (?, ?, ?, ?, ?)",
            (order_id, item.item_id, item.item_name, item.quantity, item.unit_price),
        )
    conn.commit()
    conn.close()

    cart_clear_result = "Cart clear skipped"
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.delete(f"{CART_SERVICE_URL}/api/cart/{payload.cart_id}/clear")
            if response.status_code < 300:
                cart_clear_result = "Cart cleared successfully"
            else:
                cart_clear_result = f"Cart clear returned {response.status_code}"
    except Exception:
        cart_clear_result = "Cart service not reachable during checkout"

    return {
        "message": "Order placed successfully",
        "order_id": order_id,
        "total_amount": total,
        "cart_service_result": cart_clear_result,
    }


@app.get(f"{API_PREFIX}/{{order_id}}")
def get_order(order_id: int):
    conn = get_conn()
    order = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if not order:
        conn.close()
        raise HTTPException(status_code=404, detail="Order not found")
    items = conn.execute(
        "SELECT item_id, item_name, quantity, unit_price FROM order_items WHERE order_id = ?",
        (order_id,),
    ).fetchall()
    conn.close()
    return {**dict(order), "items": [dict(i) for i in items]}


@app.get(f"{API_PREFIX}/user/{{user_id}}")
def get_user_orders(user_id: int):
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC",
        (user_id,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


@app.put(f"{API_PREFIX}/{{order_id}}")
def update_order(order_id: int, payload: OrderUpdate):
    conn = get_conn()
    existing = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Order not found")

    updated_user_id = payload.user_id if payload.user_id is not None else existing["user_id"]
    updated_cart_id = payload.cart_id if payload.cart_id is not None else existing["cart_id"]
    updated_status = payload.status if payload.status is not None else existing["status"]

    conn.execute(
        "UPDATE orders SET user_id = ?, cart_id = ?, status = ? WHERE id = ?",
        (updated_user_id, updated_cart_id, updated_status, order_id),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    conn.close()
    return {"message": "Order updated successfully", "order": dict(row)}


@app.patch(f"{API_PREFIX}/{{order_id}}/status")
def update_status(order_id: int, payload: OrderUpdate):
    if payload.status is None:
        raise HTTPException(status_code=400, detail="Status is required")
    conn = get_conn()
    existing = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Order not found")

    conn.execute("UPDATE orders SET status = ? WHERE id = ?", (payload.status, order_id))
    conn.commit()
    row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    conn.close()
    return {"message": "Order status updated", "order": dict(row)}


@app.delete(f"{API_PREFIX}/{{order_id}}")
def delete_order(order_id: int):
    conn = get_conn()
    existing = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Order not found")
    conn.execute("DELETE FROM order_items WHERE order_id = ?", (order_id,))
    conn.execute("DELETE FROM orders WHERE id = ?", (order_id,))
    conn.commit()
    conn.close()
    return {"message": "Order deleted successfully", "order_id": order_id}
