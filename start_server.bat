@echo off
echo ========================================
echo  Leave Management System
echo  Starting Development Server...
echo ========================================
echo.

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Virtual environment not found!
    echo Please run setup first.
    pause
    exit
)

REM Check if database exists
if not exist "db.sqlite3" (
    echo Database not found. Creating database...
    python manage.py makemigrations
    python manage.py migrate
    echo.
    echo Database created successfully!
    echo.
)

echo Starting Django development server...
echo.
echo Access the application at: http://127.0.0.1:8000/
echo Press CTRL+C to stop the server
echo.

python manage.py runserver

pause
