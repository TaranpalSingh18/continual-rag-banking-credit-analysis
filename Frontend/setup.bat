@echo off
REM Setup script for Continual RAG Agent - Frontend

echo.
echo ========================================
echo  Continual RAG Agent - Frontend Setup
echo ========================================
echo.

cd /d d:\agentic_ai\Frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing npm dependencies...
    call npm install
) else (
    echo npm dependencies already installed
)

echo.
echo ========================================
echo  Frontend Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Run: npm run dev
echo 2. Visit http://localhost:3000
echo.
pause
