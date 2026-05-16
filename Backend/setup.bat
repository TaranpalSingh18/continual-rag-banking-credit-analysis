@echo off
REM Setup script for Continual RAG Agent - Backend

echo.
echo ========================================
echo  Continual RAG Agent - Backend Setup
echo ========================================
echo.

cd /d d:\agentic_ai\Backend

REM Create virtual environment if it doesn't exist
if not exist ".venv\" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ========================================
echo  Backend Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Update .env with your Groq API key
echo 2. Run: python main.py
echo 3. Visit http://localhost:8000/docs
echo.
pause
