#!/usr/bin/env python3
"""
Status script for AI Mental Health Therapist
Shows current project status and running services
"""

import os
import subprocess
import requests
import time

def check_service(port, name):
    """Check if a service is running on a specific port"""
    try:
        response = requests.get(f"http://localhost:{port}", timeout=2)
        if response.status_code == 200:
            return True, f"✅ {name} is running on port {port}"
        else:
            return False, f"⚠️  {name} is responding but with status {response.status_code}"
    except requests.exceptions.RequestException:
        return False, f"❌ {name} is not running on port {port}"

def check_processes():
    """Check if the main processes are running"""
    processes = [
        ("streamlit", "Streamlit Frontend"),
        ("python.*api", "FastAPI Backend")
    ]
    
    print("🔍 Checking running processes...")
    for pattern, name in processes:
        try:
            result = subprocess.run(
                ["pgrep", "-f", pattern], 
                capture_output=True, 
                text=True
            )
            if result.returncode == 0:
                print(f"✅ {name} process is running")
            else:
                print(f"❌ {name} process is not running")
        except Exception as e:
            print(f"⚠️  Could not check {name}: {e}")

def show_project_info():
    """Show project information"""
    print("🧠 AI Mental Health Therapist - Project Status")
    print("=" * 60)
    
    # Check if virtual environment exists
    if os.path.exists("venv"):
        print("✅ Virtual environment exists")
    else:
        print("❌ Virtual environment not found")
    
    # Check if .env file exists
    if os.path.exists(".env"):
        print("✅ Environment configuration exists")
    else:
        print("❌ Environment configuration not found")
    
    # Check if model files exist
    model_cache = os.path.expanduser("~/.cache/huggingface/hub")
    if os.path.exists(model_cache):
        print("✅ Hugging Face cache directory exists")
    else:
        print("❌ Hugging Face cache directory not found")
    
    print()

def main():
    """Main status check"""
    show_project_info()
    
    # Check services
    print("🌐 Checking web services...")
    services = [
        (8501, "Streamlit Frontend"),
        (8000, "FastAPI Backend")
    ]
    
    for port, name in services:
        is_running, message = check_service(port, name)
        print(message)
    
    print()
    
    # Check processes
    check_processes()
    
    print("\n💡 Next steps:")
    print("1. To start Streamlit: streamlit run src/streamlit_app.py")
    print("2. To start API: python src/api.py")
    print("3. To run demo: python demo.py")
    print("4. To run tests: python test_therapist.py")

if __name__ == "__main__":
    main()