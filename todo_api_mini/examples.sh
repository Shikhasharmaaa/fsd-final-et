#!/bin/bash
BASE="http://127.0.0.1:5000"

echo "Resetting store..."
curl -s -X POST $BASE/reset | jq .

echo "Create todo..."
curl -s -X POST $BASE/todos -H "Content-Type: application/json" -d '{"title":"Buy milk"}' | jq .

echo "Create another with due date..."
curl -s -X POST $BASE/todos -H "Content-Type: application/json" -d '{"title":"Read book","due":"2025-12-31T10:00:00"}' | jq .

echo "List todos..."
curl -s $BASE/todos | jq .

echo "Update todo 1 (mark completed)..."
curl -s -X PUT $BASE/todos/1 -H "Content-Type: application/json" -d '{"completed": true}' | jq .

echo "Delete todo 2..."
curl -s -X DELETE $BASE/todos/2 | jq .

echo "Final list..."
curl -s $BASE/todos | jq .
