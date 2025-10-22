#!/bin/bash

echo "Starting NewShare Backend Server..."
echo

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

# Run migrations
echo "Running migrations..."
python manage.py makemigrations
python manage.py migrate

# Create admin user if not exists
echo "Creating admin user..."
python manage.py create_admin --username admin --password admin123

# Seed data
echo "Adding sample data..."
python manage.py seed_data

# Start server
echo "Starting server..."
echo "Server will be available at: http://localhost:8000"
echo "Admin panel: http://localhost:8000/admin"
echo "API: http://localhost:8000/api/"
echo
python manage.py runserver
