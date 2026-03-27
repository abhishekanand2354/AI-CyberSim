#!/bin/bash

# System requirements check script

echo "========================================"
echo "AI Cyber Sim - System Requirements Check"
echo "========================================"
echo ""

MISSING=0

# Check Python
echo -n "Python 3.8+: "
if command -v python3 &> /dev/null; then
    VERSION=$(python3 --version | awk '{print $2}')
    echo "✓ Found ($VERSION)"
else
    echo "✗ NOT FOUND"
    MISSING=$((MISSING+1))
fi

# Check Node.js
echo -n "Node.js 16+: "
if command -v node &> /dev/null; then
    VERSION=$(node --version)
    echo "✓ Found ($VERSION)"
else
    echo "✗ NOT FOUND"
    MISSING=$((MISSING+1))
fi

# Check npm
echo -n "npm: "
if command -v npm &> /dev/null; then
    VERSION=$(npm --version)
    echo "✓ Found ($VERSION)"
else
    echo "✗ NOT FOUND"
    MISSING=$((MISSING+1))
fi

# Check MongoDB
echo -n "MongoDB (running): "
if nc -z localhost 27017 2>/dev/null; then
    echo "✓ Connected"
else
    echo "✗ NOT RUNNING on localhost:27017"
    echo "  → Start with: brew services start mongodb-community"
    echo "  → Or use: docker-compose up -d"
fi

echo ""
echo "Required Files:"
echo -n "backend/.env: "
[ -f "backend/.env" ] && echo "✓" || echo "✗"

echo -n "frontend/.env: "
[ -f "frontend/.env" ] && echo "✓" || echo "✗"

echo -n "backend/requirements.txt: "
[ -f "backend/requirements.txt" ] && echo "✓" || echo "✗"

echo -n "frontend/package.json: "
[ -f "frontend/package.json" ] && echo "✓" || echo "✗"

echo ""
echo "Setup Scripts:"
echo -n "setup.sh: "
[ -f "setup.sh" ] && echo "✓" || echo "✗"

echo -n "start.sh: "
[ -f "start.sh" ] && echo "✓" || echo "✗"

echo ""
echo "========================================"
if [ $MISSING -eq 0 ]; then
    echo "✓ All system requirements are met!"
    echo ""
    echo "Next steps:"
    echo "1. ./setup.sh     (First time setup)"
    echo "2. ./start.sh     (Start the application)"
else
    echo "⚠ Some requirements are missing"
    echo ""
    echo "Install missing components and try again"
fi
echo "========================================"
