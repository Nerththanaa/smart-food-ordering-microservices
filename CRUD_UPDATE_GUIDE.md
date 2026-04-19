# CRUD Update Guide

This project now includes CRUD endpoints for all 4 backend services.

## Files changed
- `user-service/app/main.py`
- `menu-service/app/main.py`
- `cart-service/app/main.py`
- `order-service/app/main.py`

## No change needed
- `api-gateway/main.py` — the gateway already forwards GET, POST, PUT, PATCH, and DELETE.
- `requirements.txt` — no new package is required.

## User Service CRUD
File: `user-service/app/main.py`

- Create: `POST /api/users/register`
- Read all: `GET /api/users`
- Read one: `GET /api/users/{user_id}`
- Update: `PUT /api/users/{user_id}`
- Delete: `DELETE /api/users/{user_id}`
- Extra: `POST /api/users/login`

## Menu Service CRUD
File: `menu-service/app/main.py`

- Create: `POST /api/menu/items`
- Read all: `GET /api/menu/items`
- Read one: `GET /api/menu/items/{item_id}`
- Update: `PUT /api/menu/items/{item_id}`
- Delete: `DELETE /api/menu/items/{item_id}`

## Cart Service CRUD
File: `cart-service/app/main.py`

### Cart CRUD
- Create: `POST /api/cart`
- Read all: `GET /api/cart`
- Read one: `GET /api/cart/{cart_id}`
- Update: `PUT /api/cart/{cart_id}`
- Delete: `DELETE /api/cart/{cart_id}`

### Extra cart-item CRUD
- Add item: `POST /api/cart/{cart_id}/items`
- Update item: `PUT /api/cart/{cart_id}/items/{item_id}`
- Remove item: `DELETE /api/cart/{cart_id}/items/{item_id}`
- Clear cart: `DELETE /api/cart/{cart_id}/clear`
- User carts: `GET /api/cart/user/{user_id}`

## Order Service CRUD
File: `order-service/app/main.py`

- Create: `POST /api/orders/checkout`
- Read all: `GET /api/orders`
- Read one: `GET /api/orders/{order_id}`
- Update: `PUT /api/orders/{order_id}`
- Delete: `DELETE /api/orders/{order_id}`
- Extra: `PATCH /api/orders/{order_id}/status`
- Extra: `GET /api/orders/user/{user_id}`

## After replacing the files
Restart all services.
