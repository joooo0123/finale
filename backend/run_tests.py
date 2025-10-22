#!/usr/bin/env python
"""
Test runner for NewShare Backend
"""

import os
import sys
import subprocess
import requests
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


def test_server_running():
    """Test if the server is running"""
    try:
        response = requests.get("http://localhost:8000/api/products/", timeout=5)
        return response.status_code == 200
    except:
        return False


def start_server():
    """Start the Django server in background"""
    print("🚀 Starting Django server...")
    
    # Determine Python command
    if os.name == 'nt':  # Windows
        python_cmd = "venv\\Scripts\\python"
    else:  # Unix/Linux/Mac
        python_cmd = "venv/bin/python"
    
    # Start server in background
    try:
        process = subprocess.Popen(
            f"{python_cmd} manage.py runserver",
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait for server to start
        print("⏳ Waiting for server to start...")
        for i in range(30):  # Wait up to 30 seconds
            if test_server_running():
                print("✅ Server is running!")
                return process
            time.sleep(1)
        
        print("❌ Server failed to start")
        process.terminate()
        return None
        
    except Exception as e:
        print(f"❌ Failed to start server: {e}")
        return None


def run_api_tests():
    """Run API tests"""
    print("\n🧪 Running API tests...")
    
    try:
        # Import and run test script
        import test_api
        test_api.test_api()
        return True
    except Exception as e:
        print(f"❌ API tests failed: {e}")
        return False


def run_django_tests():
    """Run Django tests"""
    print("\n🧪 Running Django tests...")
    
    # Determine Python command
    if os.name == 'nt':  # Windows
        python_cmd = "venv\\Scripts\\python"
    else:  # Unix/Linux/Mac
        python_cmd = "venv/bin/python"
    
    success, output = run_command(f"{python_cmd} manage.py test", "Running Django tests")
    return success


def main():
    print("🧪 NewShare Backend Test Suite")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("❌ manage.py not found. Please run this script from the backend directory.")
        sys.exit(1)
    
    # Check if virtual environment exists
    if not os.path.exists('venv'):
        print("❌ Virtual environment not found. Please run setup first.")
        sys.exit(1)
    
    # Run Django tests
    django_success = run_django_tests()
    
    # Start server for API tests
    server_process = None
    if not test_server_running():
        server_process = start_server()
        if not server_process:
            print("❌ Failed to start server for API tests")
            sys.exit(1)
    
    # Run API tests
    api_success = run_api_tests()
    
    # Stop server if we started it
    if server_process:
        print("\n🛑 Stopping server...")
        server_process.terminate()
        server_process.wait()
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    print(f"   Django Tests: {'✅ PASSED' if django_success else '❌ FAILED'}")
    print(f"   API Tests: {'✅ PASSED' if api_success else '❌ FAILED'}")
    
    if django_success and api_success:
        print("\n🎉 All tests passed!")
        sys.exit(0)
    else:
        print("\n❌ Some tests failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()
