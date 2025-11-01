@echo off
echo ========================================
echo  Leave Management System - Setup
echo ========================================
echo.

REM Create virtual environment
echo Step 1: Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Error: Failed to create virtual environment
    pause
    exit /b 1
)
echo Virtual environment created successfully!
echo.

REM Activate virtual environment
echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat
echo.

REM Install dependencies
echo Step 3: Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

REM Create migrations
echo Step 4: Creating database migrations...
python manage.py makemigrations
if errorlevel 1 (
    echo Error: Failed to create migrations
    pause
    exit /b 1
)
echo.

REM Apply migrations
echo Step 5: Applying migrations...
python manage.py migrate
if errorlevel 1 (
    echo Error: Failed to apply migrations
    pause
    exit /b 1
)
echo Migrations applied successfully!
echo.

REM Create superuser
echo Step 6: Creating superuser account...
echo Please follow the prompts below:
echo.
python manage.py createsuperuser
echo.

echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Run 'start_server.bat' to start the development server
echo 2. Access http://127.0.0.1:8000/ in your browser
echo 3. Login with your superuser credentials
echo 4. Create leave categories in the admin panel
echo.

pause
