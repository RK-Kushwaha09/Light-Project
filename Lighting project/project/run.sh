#!/bin/bash

echo "LuminaLED - LED Lighting Company Website"
echo "========================================="
echo ""

if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.8 or higher from https://www.python.org/"
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

if ! python3 -c "import flask" 2>/dev/null; then
    echo "Installing dependencies..."
    python3 -m pip install -r requirements.txt
    echo ""
fi

echo "Initializing database and starting server..."
echo ""
echo "Access the website at: http://127.0.0.1:5000"
echo "Admin panel at: http://127.0.0.1:5000/admin/login"
echo "  Username: admin"
echo "  Password: admin123"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 app.py
