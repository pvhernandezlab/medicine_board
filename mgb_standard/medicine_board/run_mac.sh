#!/bin/bash
echo "============================================"
echo "  Medicine Gemba Board - Starting up..."
echo "============================================"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Setting up for the first time — please wait..."
    python3 -m venv venv
    echo ""
fi

# Activate virtual environment
source venv/bin/activate

# Install Flask if needed
pip install -r requirements.txt --quiet

echo "Medicine Gemba Board is starting..."
echo ""

python3 app.py
