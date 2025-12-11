#!/usr/bin/env python
"""
Setup verification script for Student Management System
Run this to check if all dependencies are installed correctly
"""

import sys

def check_python_version():
    """Check if Python version is compatible"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need Python 3.8+")
        return False

def check_django():
    """Check if Django is installed"""
    print("\nChecking Django...")
    try:
        import django
        print(f"✓ Django {django.get_version()} - OK")
        return True
    except ImportError:
        print("✗ Django not found - Run: pip install Django==4.2.7")
        return False

def check_pymongo():
    """Check if pymongo is installed"""
    print("\nChecking pymongo...")
    try:
        import pymongo
        print(f"✓ pymongo {pymongo.__version__} - OK")
        return True
    except ImportError:
        print("✗ pymongo not found - Run: pip install pymongo==4.6.0")
        return False

def check_mongodb_connection():
    """Check if MongoDB is running and accessible"""
    print("\nChecking MongoDB connection...")
    try:
        from pymongo import MongoClient
        client = MongoClient('localhost', 27017, serverSelectionTimeoutMS=2000)
        # Force connection
        client.server_info()
        print("✓ MongoDB connection - OK")
        client.close()
        return True
    except Exception as e:
        print(f"✗ MongoDB connection failed - {str(e)}")
        print("  Make sure MongoDB is installed and running")
        return False

def check_project_structure():
    """Check if project files exist"""
    print("\nChecking project structure...")
    import os
    
    required_files = [
        'manage.py',
        'requirements.txt',
        'student_management/settings.py',
        'student_management/urls.py',
        'students/views.py',
        'students/forms.py',
        'students/mongodb.py',
        'students/urls.py',
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - Missing")
            all_exist = False
    
    return all_exist

def main():
    """Main setup check function"""
    print("=" * 60)
    print("  STUDENT MANAGEMENT SYSTEM - SETUP VERIFICATION")
    print("=" * 60)
    
    checks = [
        check_python_version(),
        check_django(),
        check_pymongo(),
        check_mongodb_connection(),
        check_project_structure(),
    ]
    
    print("\n" + "=" * 60)
    if all(checks):
        print("  ✓ ALL CHECKS PASSED!")
        print("=" * 60)
        print("\nYou're ready to run the application!")
        print("\nNext steps:")
        print("  1. Run migrations: python manage.py migrate")
        print("  2. Start server: python manage.py runserver")
        print("  3. Open browser: http://127.0.0.1:8000/")
    else:
        print("  ✗ SOME CHECKS FAILED")
        print("=" * 60)
        print("\nPlease fix the issues above before running the application.")
        print("See setup_guide.txt for detailed instructions.")
    print()

if __name__ == '__main__':
    main()

