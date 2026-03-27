#!/bin/bash

# Setup script for AI Cyber Sim project

echo "========================================"
echo "AI Cyber Attack Simulation - Setup"
echo "========================================"
echo ""

# Check for MongoDB
echo "Checking for MongoDB..."
if command -v mongod &> /dev/null; then
    echo "✓ MongoDB is installed"
else
    echo "⚠ MongoDB not found. Install it from https://docs.mongodb.com/manual/installation/"
    echo "  Or run: brew install mongodb-community"
fi

# Setup Backend
echo ""
echo "Setting up backend..."
cd backend

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 is required but not installed. Install from https://www.python.org/"
    exit 1
fi

# Create virtual environment if not exists
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Create reports directory
mkdir -p reports_output

echo "✓ Backend setup complete"

# Setup Frontend
echo ""
echo "Setting up frontend..."
cd ../frontend

# Check for Node.js
if ! command -v node &> /dev/null; then
    echo "✗ Node.js is required but not installed. Install from https://nodejs.org/"
    exit 1
fi

# Install npm dependencies
if [ ! -d "node_modules" ]; then
    echo "Installing npm dependencies..."
    npm install
else
    echo "npm dependencies already installed"
fi

echo "✓ Frontend setup complete"

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To start the application:"
echo ""
echo "1. In one terminal (from project root):"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   ./run_uvicorn.sh"
echo ""
echo "2. In another terminal (from project root):"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "Then open http://localhost:5173 in your browser"
echo ""
