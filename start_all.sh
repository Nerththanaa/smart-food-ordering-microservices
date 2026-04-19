#!/usr/bin/env bash
set -e
echo "Starting all services..."
uvicorn main:app --app-dir user-service/app --port 8001 > user-service.log 2>&1 &
echo $! > user-service.pid
uvicorn main:app --app-dir menu-service/app --port 8002 > menu-service.log 2>&1 &
echo $! > menu-service.pid
uvicorn main:app --app-dir cart-service/app --port 8003 > cart-service.log 2>&1 &
echo $! > cart-service.pid
uvicorn main:app --app-dir order-service/app --port 8004 > order-service.log 2>&1 &
echo $! > order-service.pid
uvicorn main:app --app-dir api-gateway --port 8000 > api-gateway.log 2>&1 &
echo $! > api-gateway.pid
sleep 5
echo "All services started."
