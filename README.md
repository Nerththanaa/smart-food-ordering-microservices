# Smart Food Ordering System - Microservices Assignment

This project is a **complete MVP backend** for the assignment requirement on microservices and API gateway.

## Domain
Smart Food Ordering System

## Services and ports
- API Gateway -> `http://localhost:8000`
- User Service -> `http://localhost:8001`
- Menu Service -> `http://localhost:8002`
- Cart Service -> `http://localhost:8003`
- Order Service -> `http://localhost:8004`

## Direct Swagger URLs
- User: `http://localhost:8001/api/users/docs`
- Menu: `http://localhost:8002/api/menu/docs`
- Cart: `http://localhost:8003/api/cart/docs`
- Order: `http://localhost:8004/api/orders/docs`

## Swagger through API Gateway
- User: `http://localhost:8000/api/users/docs`
- Menu: `http://localhost:8000/api/menu/docs`
- Cart: `http://localhost:8000/api/cart/docs`
- Order: `http://localhost:8000/api/orders/docs`

## Install
```bash
pip install -r requirements.txt
```

## Run each service in a separate terminal
```bash
uvicorn main:app --app-dir user-service/app --reload --port 8001
uvicorn main:app --app-dir menu-service/app --reload --port 8002
uvicorn main:app --app-dir cart-service/app --reload --port 8003
uvicorn main:app --app-dir order-service/app --reload --port 8004
uvicorn main:app --app-dir api-gateway --reload --port 8000
```

## Suggested demo flow
1. Register a user
2. View menu items
3. Create a cart
4. Add menu item(s) to the cart
5. View cart
6. Checkout and create order
7. View the order using direct service URL and gateway URL

## Suggested 3-person contribution mapping
Use this if your group has **3 members**:
- Member 1: User Service
- Member 2: Menu Service + Cart Service
- Member 3: Order Service + API Gateway
- Shared task: integration testing, screenshots, and slide deck preparation
