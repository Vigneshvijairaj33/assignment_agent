#!/usr/bin/env python3
"""
Setup Verification Script
Run this to verify your installation and configuration
"""
import sys
from pathlib import Path

def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} (requires 3.9+)")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print("\nChecking dependencies...")
    required = [
        'fastapi', 'uvicorn', 'streamlit', 'langchain', 
        'langgraph', 'groq', 'chromadb', 'docx', 'reportlab',
        'apscheduler', 'fastmcp', 'pypdf', 'pydantic'
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False
    return True

def check_directories():
    """Check if required directories exist"""
    print("\nChecking directories...")
    dirs = [
        'backend/app',
        'frontend/streamlit_app',
        'data/uploads',
        'data/generated',
        'logs',
        'db/chroma_db'
    ]
    
    all_exist = True
    for dir_path in dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path}")
            all_exist = False
    
    return all_exist

def check_env_file():
    """Check .env file configuration"""
    print("\nChecking .env file...")
    env_path = Path('.env')
    
    if not env_path.exists():
        print("❌ .env file not found")
        return False
    
    with open(env_path, 'r') as f:
        content = f.read()
    
    required_vars = [
        'GROQ_API_KEY',
        'SMTP_HOST',
        'SMTP_PORT',
        'SMTP_EMAIL',
        'SMTP_PASSWORD'
    ]
    
    all_configured = True
    for var in required_vars:
        if var in content and 'your_' not in content.split(var)[1].split('\n')[0]:
            print(f"✅ {var}")
        else:
            print(f"❌ {var} (not configured)")
            all_configured = False
    
    return all_configured

def check_file_structure():
    """Check if key files exist"""
    print("\nChecking file structure...")
    files = [
        'backend/app/main.py',
        'backend/app/config.py',
        'backend/app/agents/graph.py',
        'backend/app/mcp/server.py',
        'frontend/streamlit_app/app.py',
        'requirements.txt',
        'README.md'
    ]
    
    all_exist = True
    for file_path in files:
        path = Path(file_path)
        if path.exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}")
            all_exist = False
    
    return all_exist

def main():
    """Run all checks"""
    print("=" * 60)
    print("MCP Smart Productivity Agent - Setup Verification")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Directories", check_directories),
        ("Environment Variables", check_env_file),
        ("File Structure", check_file_structure)
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ Error checking {name}: {e}")
            results.append((name, False))
    
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    
    all_passed = True
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
        if not result:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 All checks passed! You're ready to run the application.")
        print("\nNext steps:")
        print("  Windows: run.bat")
        print("  Linux/Mac: bash run.sh")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nSee QUICKSTART.md for detailed setup instructions.")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
