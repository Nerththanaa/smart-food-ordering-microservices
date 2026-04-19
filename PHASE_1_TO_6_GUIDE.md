# Phase 1 to Phase 6 Completion Guide

## Phase 1 - Domain and service selection
**Chosen domain:** Smart Food Ordering System

**Why this domain works**
- It is a real-world business scenario.
- It can be separated into independent business capabilities.
- It is easy to demonstrate the purpose of an API gateway.

**Chosen microservices**
1. User Service
2. Menu Service
3. Cart Service
4. Order Service
5. API Gateway

**3-person team split**
- Member 1 -> User Service
- Member 2 -> Menu Service + Cart Service
- Member 3 -> Order Service + API Gateway
- Shared -> integration testing, screenshots, and presentation

---

## Phase 2 - Project structure and implementation plan

### Ports
- API Gateway -> 8000
- User Service -> 8001
- Menu Service -> 8002
- Cart Service -> 8003
- Order Service -> 8004

### Responsibilities
- User Service: registration, login, profile
- Menu Service: food item listing and management
- Cart Service: create cart, add items, view cart, clear cart
- Order Service: checkout, view order, update order status
- API Gateway: route all requests through one public entry point

---

## Phase 3 - API Gateway explanation
Without a gateway, the client must call multiple ports directly.
With a gateway, the client uses only `localhost:8000`.

Examples:
- Direct: `localhost:8001/api/users/1`
- Via gateway: `localhost:8000/api/users/1`

This solves the "multiple ports" problem required in the assignment brief.

---

## Phase 4 - Working solution
This project folder already contains a working FastAPI solution:
- `user-service/app/main.py`
- `menu-service/app/main.py`
- `cart-service/app/main.py`
- `order-service/app/main.py`
- `api-gateway/main.py`

### Run commands
```bash
pip install -r requirements.txt
uvicorn main:app --app-dir user-service/app --reload --port 8001
uvicorn main:app --app-dir menu-service/app --reload --port 8002
uvicorn main:app --app-dir cart-service/app --reload --port 8003
uvicorn main:app --app-dir order-service/app --reload --port 8004
uvicorn main:app --app-dir api-gateway --reload --port 8000
```

Or use:
```bash
./start_all.sh
```

---

## Phase 5 - Testing and screenshots
The `screenshots/` folder already contains:
- direct Swagger captures
- gateway Swagger captures
- direct endpoint response captures
- gateway endpoint response captures
- final runtime / terminal capture

These are ready to be added to the slide deck.

---

## Phase 6 - Slide deck
The slide deck should include:
1. Title and domain
2. Problem statement
3. Microservices identified
4. Need for API Gateway
5. Architecture diagram
6. Folder structure
7. Direct Swagger screenshots
8. Gateway Swagger screenshots
9. Direct endpoint screenshots
10. Gateway endpoint screenshots
11. Member contributions
12. Conclusion

For a 3-member group, update the final contribution slide like this:
- Member 1 -> User Service
- Member 2 -> Menu Service + Cart Service
- Member 3 -> Order Service + API Gateway
- Shared -> testing, screenshots, and slide deck
