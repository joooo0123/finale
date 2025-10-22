#!/usr/bin/env python
"""
Start server script for NewShare Backend
"""

import os
import sys
import subprocess
import time


def run_command(command, description=""):
    """Run a command and return the result"""
    print(f"🔄 {description}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} - Success")
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed: {e.stderr}")
        return False, e.stderr


def main():
    print("🚀 Starting NewShare Backend Server...")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("❌ manage.py not found. Please run this script from the backend directory.")
        sys.exit(1)
    
    # Check if virtual environment exists
    if not os.path.exists('venv'):
        print("📦 Virtual environment not found. Creating one...")
        success, output = run_command("python -m venv venv", "Creating virtual environment")
        if not success:
            print("❌ Failed to create virtual environment")
            sys.exit(1)
    
    # Determine activation command
    if os.name == 'nt':  # Windows
        activate_cmd = "venv\\Scripts\\activate"
        python_cmd = "venv\\Scripts\\python"
        pip_cmd = "venv\\Scripts\\pip"
    else:  # Unix/Linux/Mac
        activate_cmd = "source venv/bin/activate"
        python_cmd = "venv/bin/python"
        pip_cmd = "venv/bin/pip"
    
    # Install requirements
    print("\n📥 Installing requirements...")
    success, output = run_command(f"{pip_cmd} install -r requirements.txt", "Installing requirements")
    if not success:
        print("❌ Failed to install requirements")
        sys.exit(1)
    
    # Run migrations
    print("\n🗄️ Running database migrations...")
    success, output = run_command(f"{python_cmd} manage.py makemigrations", "Creating migrations")
    if not success:
        print("⚠️ Migrations might already be up to date")
    
    success, output = run_command(f"{python_cmd} manage.py migrate", "Applying migrations")
    if not success:
        print("❌ Failed to run migrations")
        sys.exit(1)
    
    # Create admin user
    print("\n👤 Setting up admin user...")
    success, output = run_command(f"{python_cmd} manage.py create_admin --username admin --password admin123", "Creating admin user")
    if not success:
        print("⚠️ Admin user might already exist")
    
    # Seed data
    print("\n🌱 Adding sample data...")
    success, output = run_command(f"{python_cmd} manage.py seed_data", "Adding sample data")
    if not success:
        print("⚠️ Sample data might already exist")
    
    print("\n" + "=" * 60)
    print("🎉 Setup complete! Starting server...")
    print("\n🌐 Server will be available at:")
    print("   • Main site: http://localhost:8000")
    print("   • Admin panel: http://localhost:8000/admin")
    print("   • API: http://localhost:8000/api/")
    print("\n🔑 Admin credentials:")
    print("   • Username: admin")
    print("   • Password: admin123")
    print("\n" + "=" * 60)
    print("🚀 Starting Django development server...")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    
    # Start the server
    try:
        subprocess.run(f"{python_cmd} manage.py runserver", shell=True)
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped. Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
