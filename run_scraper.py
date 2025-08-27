#!/usr/bin/env python3
"""
Web Scraper Pro Launcher Script
This script checks dependencies and launches the web scraper GUI application.
"""

import sys
import subprocess
import importlib.util

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'tkinter',
        'requests',
        'bs4',
        'selenium',
        'pandas',
        'openpyxl'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        if package == 'tkinter':
            # tkinter is built into Python
            try:
                import tkinter
                print(f"✅ {package} (built-in)")
            except ImportError:
                missing_packages.append(package)
                print(f"❌ {package} - Not available")
        elif package == 'bs4':
            # BeautifulSoup4
            try:
                import bs4
                print(f"✅ {package} (BeautifulSoup4)")
            except ImportError:
                missing_packages.append(package)
                print(f"❌ {package} - Not available")
        else:
            try:
                importlib.import_module(package)
                print(f"✅ {package}")
            except ImportError:
                missing_packages.append(package)
                print(f"❌ {package} - Not available")
    
    return missing_packages

def install_dependencies():
    """Install missing dependencies"""
    print("\n🔧 Installing missing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def run_application():
    """Run the web scraper application"""
    print("\n🚀 Launching Web Scraper Pro...")
    try:
        import web_scraper_gui
        print("✅ Application launched successfully!")
    except ImportError as e:
        print(f"❌ Failed to import application: {e}")
        return False
    except Exception as e:
        print(f"❌ Application error: {e}")
        return False
    return True

def main():
    """Main launcher function"""
    print("🌐 Web Scraper Pro - Launcher")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check dependencies
    print("\n📦 Checking dependencies...")
    missing_packages = check_dependencies()
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        response = input("Do you want to install missing dependencies? (y/n): ").lower().strip()
        
        if response in ['y', 'yes']:
            if not install_dependencies():
                print("❌ Failed to install dependencies. Please install manually:")
                print("pip install -r requirements.txt")
                sys.exit(1)
        else:
            print("❌ Cannot run application without required dependencies.")
            print("Please install manually: pip install -r requirements.txt")
            sys.exit(1)
    
    # Run the application
    if run_application():
        print("\n🎉 Application started successfully!")
        print("If the GUI doesn't appear, check the console for error messages.")
    else:
        print("\n❌ Failed to start application.")
        sys.exit(1)

if __name__ == "__main__":
    main()
