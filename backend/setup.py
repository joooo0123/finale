#!/usr/bin/env python
"""
Setup script for NewShare Backend
"""

import os
import sys
import subprocess


def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr


def main():
    print("🚀 Setting up NewShare Backend...")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Create virtual environment
    print("\n📦 Creating virtual environment...")
    success, output = run_command("python -m venv venv")
    if not success:
        print(f"❌ Failed to create virtual environment: {output}")
        sys.exit(1)
    print("✅ Virtual environment created")
    
    # Activate virtual environment and install requirements
    print("\n📥 Installing requirements...")
    if os.name == 'nt':  # Windows
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
    else:  # Unix/Linux/Mac
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
    
    success, output = run_command(f"{pip_cmd} install -r requirements.txt")
    if not success:
        print(f"❌ Failed to install requirements: {output}")
        sys.exit(1)
    print("✅ Requirements installed")
    
    # Run migrations
    print("\n🗄️ Setting up database...")
    success, output = run_command(f"{activate_cmd} && python manage.py makemigrations")
    if not success:
        print(f"❌ Failed to create migrations: {output}")
        sys.exit(1)
    
    success, output = run_command(f"{activate_cmd} && python manage.py migrate")
    if not success:
        print(f"❌ Failed to run migrations: {output}")
        sys.exit(1)
    print("✅ Database setup complete")
    
    # Create admin user
    print("\n👤 Creating admin user...")
    success, output = run_command(f"{activate_cmd} && python manage.py create_admin --username admin --password admin123")
    if success:
        print("✅ Admin user created (username: admin, password: admin123)")
    else:
        print(f"⚠️ Admin user might already exist: {output}")
    
    # Seed data
    print("\n🌱 Adding sample data...")
    success, output = run_command(f"{activate_cmd} && python manage.py seed_data")
    if success:
        print("✅ Sample data added")
    else:
        print(f"⚠️ Sample data might already exist: {output}")
    
    print("\n" + "=" * 50)
    print("🎉 Setup complete!")
    print("\n📋 Next steps:")
    print("1. Activate virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. Start the server:")
    print("   python manage.py runserver")
    print("\n🌐 Server will be available at:")
    print("   • Main site: http://localhost:8000")
    print("   • Admin panel: http://localhost:8000/admin")
    print("   • API: http://localhost:8000/api/")
    print("\n🔑 Admin credentials:")
    print("   • Username: admin")
    print("   • Password: admin123")


if __name__ == "__main__":
    main()
