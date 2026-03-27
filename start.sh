#!/bin/bash

# Start both backend and frontend services for the AI Cyber Sim project

echo "========================================"
echo "Starting AI Cyber Attack Simulation"
echo "========================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get the project root directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Check if MongoDB is running
echo "Checking MongoDB connection..."
if ! nc -z localhost 27017 2>/dev/null; then
    echo -e "${YELLOW}⚠ Warning: MongoDB not found on localhost:27017${NC}"
    echo "To start MongoDB, run: mongod"
    echo "Or install it: brew install mongodb-community"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Start backend
echo ""
echo -e "${GREEN}Starting Backend...${NC}"
cd "$SCRIPT_DIR/backend"

# Activate virtual environment if it doesn't exist, create it
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import fastapi" 2>/dev/null; then
    echo "Installing Python dependencies..."
    pip install -r requirements.txt
fi

# Create reports directory
mkdir -p reports_output

# Start the backend server in background
echo "Backend starting on http://localhost:8000"
echo "API docs: http://localhost:8000/docs"
./run_uvicorn.sh &
BACKEND_PID=$!

# Give backend time to start
sleep 3

# Start frontend
echo ""
echo -e "${GREEN}Starting Frontend...${NC}"
cd "$SCRIPT_DIR/frontend"

# Check and install npm dependencies if needed
if [ ! -d "node_modules" ]; then
    echo "Installing npm dependencies..."
    npm install
fi

echo "Frontend starting on http://localhost:5173"
npm run dev &
FRONTEND_PID=$!

# Give frontend time to start
sleep 2

echo ""
echo -e "${GREEN}========================================"
echo "✓ Both services are running!"
echo "========================================${NC}"
echo ""
echo "Frontend: http://localhost:5173"
echo "Backend API: http://localhost:8000"
echo "API Documentation: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both services"
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo -e "${YELLOW}Shutting down services...${NC}"
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    wait $BACKEND_PID 2>/dev/null
    wait $FRONTEND_PID 2>/dev/null
    echo -e "${GREEN}Services stopped${NC}"
    exit 0
}

# Set up trap to cleanup on Ctrl+C
trap cleanup SIGINT SIGTERM

# Wait for both processes
wait
