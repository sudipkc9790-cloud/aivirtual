#!/usr/bin/env python3
"""
Startup script for AI Mental Health Therapist
Allows easy launching of different components
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'fastapi', 'transformers', 'torch', 'langchain'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing required packages: {', '.join(missing_packages)}")
        print("Please install them with: pip install -r requirements.txt")
        return False
    
    print("✅ All required packages are installed")
    return True

def check_env_file():
    """Check if .env file exists"""
    if not Path('.env').exists():
        print("⚠️  .env file not found")
        print("Creating .env from .env.example...")
        
        if Path('.env.example').exists():
            try:
                import shutil
                shutil.copy('.env.example', '.env')
                print("✅ .env file created from .env.example")
                print("Please edit .env with your preferred settings")
            except Exception as e:
                print(f"❌ Error creating .env: {e}")
                return False
        else:
            print("❌ .env.example not found")
            return False
    
    return True

def start_streamlit():
    """Start Streamlit frontend"""
    print("🚀 Starting Streamlit frontend...")
    print("📱 Opening browser to: http://localhost:8501")
    
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "src/streamlit_app.py", "--server.port", "8501"
        ], check=True)
    except KeyboardInterrupt:
        print("\n🛑 Streamlit stopped by user")
    except Exception as e:
        print(f"❌ Error starting Streamlit: {e}")

def start_fastapi():
    """Start FastAPI backend"""
    print("🚀 Starting FastAPI backend...")
    print("🔌 API available at: http://localhost:8000")
    print("📚 API docs at: http://localhost:8000/docs")
    
    try:
        subprocess.run([
            sys.executable, "src/api.py"
        ], check=True)
    except KeyboardInterrupt:
        print("\n🛑 FastAPI stopped by user")
    except Exception as e:
        print(f"❌ Error starting FastAPI: {e}")

def start_both():
    """Start both backend and frontend"""
    print("🚀 Starting both backend and frontend...")
    
    # Start backend in background
    print("🔌 Starting FastAPI backend...")
    backend_process = subprocess.Popen([
        sys.executable, "src/api.py"
    ])
    
    # Wait a moment for backend to start
    time.sleep(3)
    
    # Start frontend
    print("📱 Starting Streamlit frontend...")
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "src/streamlit_app.py", "--server.port", "8501"
        ], check=True)
    except KeyboardInterrupt:
        print("\n🛑 Stopping services...")
    finally:
        # Stop backend
        backend_process.terminate()
        print("✅ Backend stopped")

def main():
    """Main startup function"""
    print("🧠 AI Mental Health Therapist - Startup")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check environment file
    if not check_env_file():
        print("⚠️  Continuing without .env file...")
    
    print("\n🚀 Choose startup option:")
    print("1. Streamlit Frontend Only (recommended for testing)")
    print("2. FastAPI Backend Only")
    print("3. Both Backend + Frontend")
    print("4. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == "1":
                start_streamlit()
                break
            elif choice == "2":
                start_fastapi()
                break
            elif choice == "3":
                start_both()
                break
            elif choice == "4":
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please enter 1, 2, 3, or 4.")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            break

if __name__ == "__main__":
    main()