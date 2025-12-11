@echo off
echo ====================================================================
echo   STUDENT MANAGEMENT SYSTEM - Starting Server
echo ====================================================================
echo.

REM Check if MongoDB is running
echo Checking MongoDB status...
sc query MongoDB >nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: MongoDB service not found or not running
    echo Please make sure MongoDB is installed and running
    echo.
    pause
)

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo.
echo Running setup verification...
python check_setup.py

echo.
echo ====================================================================
echo Starting Django development server...
echo ====================================================================
echo.
echo The application will be available at: http://127.0.0.1:8000/
echo Press CTRL+C to stop the server
echo.

python manage.py runserver

pause

