@echo off
echo ============================================
echo   Medicine Board - Starting up...
echo ============================================
echo.

REM Create virtual environment if it doesn't exist yet
IF NOT EXIST "venv" (
    echo Setting up for the first time - please wait...
    python -m venv venv
    echo.
)

REM Activate virtual environment
call venv\Scripts\activate

REM Install Flask if needed
pip install -r requirements.txt --quiet

REM Start the app
echo Medicine Board is starting...
echo.
python app.py

pause
