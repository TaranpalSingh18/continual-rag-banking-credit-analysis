#!/bin/bash

# Setup script for Continual RAG Agent - Backend (macOS/Linux)

echo ""
echo "========================================"
echo " Continual RAG Agent - Backend Setup"
echo "========================================"
echo ""

cd d/agentic_ai/Backend

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
python -m pip install --upgrade pip

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "========================================"
echo " Backend Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Update .env with your Groq API key"
echo "2. Run: python main.py"
echo "3. Visit http://localhost:8000/docs"
echo ""
