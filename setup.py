"""
Simple setup script for QueryGenius Project
"""

import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("✗ Failed to install dependencies")
        return False
    return True

def create_directories():
    """Create necessary directories"""
    dirs = ["data", "results", "docs"]
    for dir_name in dirs:
        os.makedirs(dir_name, exist_ok=True)
        print(f"✓ Created directory: {dir_name}")

def main():
    print("=== QueryGenius Setup ===\n")
    
    print("1. Creating directories...")
    create_directories()
    
    print("\n2. Installing dependencies...")
    if install_requirements():
        print("\n✅ Setup complete!")
        print("\nNext steps:")
        print("1. Add PDF files to the 'data/' folder")
        print("2. Run: python main.py")
        print("3. Start API: python api_server.py")
    else:
        print("\n❌ Setup failed. Please check your Python environment.")

if __name__ == "__main__":
    main()