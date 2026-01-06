#!/bin/bash
# Quick test script for AdaRoute-RAG

set -e

echo "=========================================="
echo "AdaRoute-RAG Quick Test"
echo "=========================================="
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if we're in the right directory
if [ ! -f "requirements.txt" ]; then
    echo -e "${RED}Error: Please run this script from the project root directory${NC}"
    exit 1
fi

echo "1. Running setup verification..."
if python3 scripts/verify_setup.py; then
    echo -e "${GREEN}✓ Setup verification passed${NC}"
else
    echo -e "${RED}✗ Setup verification failed${NC}"
    exit 1
fi
echo ""

echo "2. Running unit tests..."
if PYTHONPATH=. python3 -m pytest tests/ -v --tb=short -q; then
    echo -e "${GREEN}✓ All tests passed${NC}"
else
    echo -e "${RED}✗ Some tests failed${NC}"
    exit 1
fi
echo ""

echo "3. Testing API (if server is running)..."
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ Server is running${NC}"
    
    echo "   Testing health endpoint..."
    HEALTH=$(curl -s http://localhost:8000/health)
    if echo "$HEALTH" | grep -q "ok"; then
        echo -e "${GREEN}✓ Health check passed${NC}"
    else
        echo -e "${YELLOW}⚠ Health check returned unexpected response${NC}"
    fi
    
    echo "   Testing query endpoint..."
    QUERY_RESPONSE=$(curl -s -X POST http://localhost:8000/query \
        -H "Content-Type: application/json" \
        -d '{"query_text": "What is Paris?"}')
    
    if echo "$QUERY_RESPONSE" | grep -q "query_id"; then
        echo -e "${GREEN}✓ Query endpoint works${NC}"
        echo "   Response preview:"
        echo "$QUERY_RESPONSE" | python3 -m json.tool 2>/dev/null | head -10 || echo "$QUERY_RESPONSE" | head -5
    else
        echo -e "${YELLOW}⚠ Query endpoint returned unexpected response${NC}"
    fi
else
    echo -e "${YELLOW}⚠ Server is not running. Start it with: make run${NC}"
    echo "   (This is optional - unit tests already passed)"
fi
echo ""

echo "=========================================="
echo -e "${GREEN}All checks completed!${NC}"
echo "=========================================="

