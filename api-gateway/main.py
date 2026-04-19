from typing import Any, Dict
from fastapi import FastAPI, HTTPException, Body
import httpx

app = FastAPI(
    title="Smart Food Ordering API Gateway",
    description="Unified API Gateway for User Service, Menu Service, and Order Service",
    version="1.0.0"
)

USER_SERVICE = "http://127.0.0.1:8001"
MENU_SERVICE = "http://127.0.0.1:8002"
ORDER_SERVICE = "http://127.0.0.1:8003"


async def forward_request(method: str, url: str, payload: Dict[str, Any] = None):
    async with httpx.AsyncClient() as client:
        try:
            if method == "GET":
                response = await client.get(url)
            elif method == "POST":
                response = await client.post(url, json=payload)
            elif method == "PUT":
                response = await client.put(url, json=payload)
            elif method == "PATCH":
                response = await client.patch(url, json=payload)
            elif method == "DELETE":
                response = await client.delete(url)
            else:
                raise HTTPException(status_code=405, detail="Method not allowed")

            return response.json()
        except httpx.RequestError:
            raise HTTPException(status_code=503, detail=f"Service unavailable: {url}")


# -----------------------------
# Gateway endpoints
# -----------------------------
@app.get("/", tags=["Gateway"])
def gateway_info():
    return {
        "message": "Smart Food Ordering API Gateway is running",
        "services": {
            "user-service": USER_SERVICE,
            "menu-service": MENU_SERVICE,
            "order-service": ORDER_SERVICE
        }
    }


@app.get("/health", tags=["Gateway"])
async def health_check():
    return {
        "gateway": "running",
        "user-service": "running",
        "menu-service": "running",
        "order-service": "running"
    }


# -----------------------------
# User Service routes
# -----------------------------
@app.post("/api/users/register", tags=["User Service"])
async def register_user(payload: Dict[str, Any] = Body(...)):
    return await forward_request("POST", f"{USER_SERVICE}/api/users/register", payload)


@app.post("/api/users/login", tags=["User Service"])
async def login_user(payload: Dict[str, Any] = Body(...)):
    return await forward_request("POST", f"{USER_SERVICE}/api/users/login", payload)


@app.get("/api/users", tags=["User Service"])
async def get_all_users():
    return await forward_request("GET", f"{USER_SERVICE}/api/users")


@app.get("/api/users/{user_id}", tags=["User Service"])
async def get_user(user_id: int):
    return await forward_request("GET", f"{USER_SERVICE}/api/users/{user_id}")


@app.put("/api/users/{user_id}", tags=["User Service"])
async def update_user(user_id: int, payload: Dict[str, Any] = Body(...)):
    return await forward_request("PUT", f"{USER_SERVICE}/api/users/{user_id}", payload)


@app.delete("/api/users/{user_id}", tags=["User Service"])
async def delete_user(user_id: int):
    return await forward_request("DELETE", f"{USER_SERVICE}/api/users/{user_id}")


# -----------------------------
# Menu Service routes
# -----------------------------
@app.post("/api/menu/items", tags=["Menu Service"])
async def create_menu_item(payload: Dict[str, Any] = Body(...)):
    return await forward_request("POST", f"{MENU_SERVICE}/api/menu/items", payload)


@app.get("/api/menu/items", tags=["Menu Service"])
async def get_menu_items():
    return await forward_request("GET", f"{MENU_SERVICE}/api/menu/items")


@app.get("/api/menu/items/{item_id}", tags=["Menu Service"])
async def get_menu_item(item_id: int):
    return await forward_request("GET", f"{MENU_SERVICE}/api/menu/items/{item_id}")


@app.put("/api/menu/items/{item_id}", tags=["Menu Service"])
async def update_menu_item(item_id: int, payload: Dict[str, Any] = Body(...)):
    return await forward_request("PUT", f"{MENU_SERVICE}/api/menu/items/{item_id}", payload)


@app.delete("/api/menu/items/{item_id}", tags=["Menu Service"])
async def delete_menu_item(item_id: int):
    return await forward_request("DELETE", f"{MENU_SERVICE}/api/menu/items/{item_id}")


# -----------------------------
# Order Service routes
# -----------------------------
@app.post("/api/orders", tags=["Order Service"])
async def create_order(payload: Dict[str, Any] = Body(...)):
    return await forward_request("POST", f"{ORDER_SERVICE}/api/orders", payload)


@app.get("/api/orders", tags=["Order Service"])
async def get_all_orders():
    return await forward_request("GET", f"{ORDER_SERVICE}/api/orders")


@app.get("/api/orders/{order_id}", tags=["Order Service"])
async def get_order(order_id: int):
    return await forward_request("GET", f"{ORDER_SERVICE}/api/orders/{order_id}")


@app.put("/api/orders/{order_id}", tags=["Order Service"])
async def update_order(order_id: int, payload: Dict[str, Any] = Body(...)):
    return await forward_request("PUT", f"{ORDER_SERVICE}/api/orders/{order_id}", payload)


@app.delete("/api/orders/{order_id}", tags=["Order Service"])
async def delete_order(order_id: int):
    return await forward_request("DELETE", f"{ORDER_SERVICE}/api/orders/{order_id}")


@app.patch("/api/orders/{order_id}/status", tags=["Order Service"])
async def update_order_status(order_id: int, payload: Dict[str, Any] = Body(...)):
    return await forward_request("PATCH", f"{ORDER_SERVICE}/api/orders/{order_id}/status", payload)