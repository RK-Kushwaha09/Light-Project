@echo off
echo LuminaLED - LED Lighting Company Website
echo =========================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed.
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo Python version:
python --version
echo.

python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    python -m pip install -r requirements.txt
    echo.
)

echo Initializing database and starting server...
echo.
echo Access the website at: http://127.0.0.1:5000
echo Admin panel at: http://127.0.0.1:5000/admin/login
echo   Username: admin
echo   Password: admin123
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py
pause
