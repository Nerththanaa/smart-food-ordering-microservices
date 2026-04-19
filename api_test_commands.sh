#!/usr/bin/env bash
set -e
echo "Health checks"
curl -s http://localhost:8001/api/users/health && echo
curl -s http://localhost:8002/api/menu/health && echo
curl -s http://localhost:8003/api/cart/health && echo
curl -s http://localhost:8004/api/orders/health && echo
curl -s http://localhost:8000/ && echo

echo "Direct docs"
echo http://localhost:8001/api/users/docs
echo http://localhost:8002/api/menu/docs
echo http://localhost:8003/api/cart/docs
echo http://localhost:8004/api/orders/docs

echo "Gateway docs"
echo http://localhost:8000/api/users/docs
echo http://localhost:8000/api/menu/docs
echo http://localhost:8000/api/cart/docs
echo http://localhost:8000/api/orders/docs
