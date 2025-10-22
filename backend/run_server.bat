@echo off
echo Starting NewShare Backend Server...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate

REM Install requirements
echo Installing requirements...
pip install -r requirements.txt

REM Run migrations
echo Running migrations...
python manage.py makemigrations
python manage.py migrate

REM Create admin user if not exists
echo Creating admin user...
python manage.py create_admin --username admin --password admin123

REM Seed data
echo Adding sample data...
python manage.py seed_data

REM Start server
echo Starting server...
echo Server will be available at: http://localhost:8000
echo Admin panel: http://localhost:8000/admin
echo API: http://localhost:8000/api/
echo.
python manage.py runserver
