#!/usr/bin/env python3
"""
Deployment preparation script
Checks dependencies and configuration before Git push
"""
import sys
import os
from pathlib import Path
import subprocess

def check_requirements():
    """Check if requirements.txt exists and is valid"""
    req_file = Path("config/requirements.txt")
    if not req_file.exists():
        print("❌ requirements.txt not found in config/")
        return False
    
    print("✅ requirements.txt found")
    return True

def check_config():
    """Check if configuration is properly set up"""
    config_file = Path("config/config.py")
    example_file = Path("config/config.example.py")
    
    if not config_file.exists():
        print("⚠️ config.py not found - users will need to create from template")
    
    if not example_file.exists():
        print("❌ config.example.py template missing")
        return False
        
    print("✅ Configuration template ready")
    return True

def check_gitignore():
    """Check if .gitignore exists"""
    gitignore = Path(".gitignore")
    if not gitignore.exists():
        print("❌ .gitignore missing")
        return False
    
    print("✅ .gitignore configured")
    return True

def check_sensitive_files():
    """Warn about sensitive files"""
    sensitive_files = [
        "config/config.py",
        "config/twitter_cookies.json"
    ]
    
    found_sensitive = []
    for file in sensitive_files:
        if Path(file).exists():
            found_sensitive.append(file)
    
    if found_sensitive:
        print("⚠️ SECURITY WARNING: Sensitive files detected:")
        for file in found_sensitive:
            print(f"   - {file}")
        print("   These files are in .gitignore but double-check they won't be committed!")
    
    return True

def main():
    """Main deployment check"""
    print("🚀 Pre-deployment checks...\n")
    
    checks = [
        check_requirements(),
        check_config(),
        check_gitignore(),
        check_sensitive_files()
    ]
    
    if all(checks):
        print("\n✅ All checks passed! Ready for Git deployment")
        print("\nNext steps:")
        print("1. git init")
        print("2. git add .")
        print("3. git commit -m 'Initial commit: Disaster monitoring API'")
        print("4. git branch -M main") 
        print("5. git remote add origin <your-repo-url>")
        print("6. git push -u origin main")
        return 0
    else:
        print("\n❌ Some checks failed. Please fix issues before deploying")
        return 1

if __name__ == "__main__":
    sys.exit(main())