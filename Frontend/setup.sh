#!/bin/bash

# Setup script for Continual RAG Agent - Frontend (macOS/Linux)

echo ""
echo "========================================"
echo " Continual RAG Agent - Frontend Setup"
echo "========================================"
echo ""

cd d/agentic_ai/Frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing npm dependencies..."
    npm install
else
    echo "npm dependencies already installed"
fi

echo ""
echo "========================================"
echo " Frontend Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Run: npm run dev"
echo "2. Visit http://localhost:3000"
echo ""
