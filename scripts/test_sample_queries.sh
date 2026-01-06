#!/bin/bash
# Test script for sample queries
# Usage: ./scripts/test_sample_queries.sh

set -e

BASE_URL="http://localhost:8000"

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}AdaRoute-RAG Sample Queries Test${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# Check if server is running
if ! curl -s "$BASE_URL/health" > /dev/null; then
    echo -e "${YELLOW}⚠ Warning: Server may not be running at $BASE_URL${NC}"
    echo "Start the server with: make run"
    echo ""
fi

# Test Health Check
echo -e "${GREEN}1. Testing Health Check...${NC}"
curl -s "$BASE_URL/health" | python3 -m json.tool
echo ""

# SIMPLE Queries
echo -e "${GREEN}2. Testing SIMPLE Query: 'What is Paris?'${NC}"
curl -s -X POST "$BASE_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is Paris?"}' | python3 -m json.tool
echo -e "\n"

echo -e "${GREEN}3. Testing SIMPLE Query: 'What is Python?'${NC}"
curl -s -X POST "$BASE_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is Python?"}' | python3 -m json.tool
echo -e "\n"

# MODERATE Queries
echo -e "${GREEN}4. Testing MODERATE Query: 'What are the main features of machine learning algorithms?'${NC}"
curl -s -X POST "$BASE_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What are the main features of machine learning algorithms?"}' | python3 -m json.tool
echo -e "\n"

echo -e "${GREEN}5. Testing MODERATE Query: 'How does BERT work in natural language processing?'${NC}"
curl -s -X POST "$BASE_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"query_text": "How does BERT work in natural language processing?"}' | python3 -m json.tool
echo -e "\n"

# COMPLEX Queries
echo -e "${GREEN}6. Testing COMPLEX Query: 'Compare Paris vs London'${NC}"
curl -s -X POST "$BASE_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"query_text": "Compare Paris vs London"}' | python3 -m json.tool
echo -e "\n"

echo -e "${GREEN}7. Testing COMPLEX Query: 'What is the difference between Python and Java?'${NC}"
curl -s -X POST "$BASE_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is the difference between Python and Java?"}' | python3 -m json.tool
echo -e "\n"

# Custom Query ID
echo -e "${GREEN}8. Testing with Custom Query ID${NC}"
curl -s -X POST "$BASE_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"query_id": "test-query-123", "query_text": "What is Paris?"}' | python3 -m json.tool
echo -e "\n"

# Metrics
echo -e "${GREEN}9. Viewing Metrics${NC}"
curl -s "$BASE_URL/metrics/basic" | python3 -m json.tool
echo ""

echo -e "${BLUE}========================================${NC}"
echo -e "${GREEN}All tests completed!${NC}"
echo -e "${BLUE}========================================${NC}"

