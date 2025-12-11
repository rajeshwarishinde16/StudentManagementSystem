@echo off
echo ====================================================================
echo   STUDENT MANAGEMENT SYSTEM - Installing Dependencies
echo ====================================================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo Installing required Python packages...
echo.

pip install -r requirements.txt

if %errorlevel% equ 0 (
    echo.
    echo ====================================================================
    echo   Installation completed successfully!
    echo ====================================================================
    echo.
    echo Next steps:
    echo   1. Make sure MongoDB is installed and running
    echo   2. Run: python manage.py migrate
    echo   3. Run: python manage.py runserver
    echo   4. Open: http://127.0.0.1:8000/
    echo.
    echo Or simply double-click run_server.bat
    echo.
) else (
    echo.
    echo ====================================================================
    echo   Installation failed!
    echo ====================================================================
    echo.
    echo Please check the error messages above and try again.
    echo.
)

pause

