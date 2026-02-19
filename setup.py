#!/usr/bin/env python3
"""
Quick setup and test runner for AgenticAscent
Run this to setup and test everything in one go
"""

import subprocess
import sys
import os
from pathlib import Path

class Setup:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.venv_path = self.project_root / "venv"
        
    def run_command(self, cmd, description=""):
        """Run shell command and return success status"""
        try:
            if description:
                print(f"\n▶️  {description}")
            print(f"   Running: {cmd}")
            result = subprocess.run(cmd, shell=True, cwd=self.project_root)
            return result.returncode == 0
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return False
    
    def check_venv(self):
        """Check if virtual environment exists"""
        return (self.venv_path / "bin" / "python").exists() or \
               (self.venv_path / "Scripts" / "python.exe").exists()
    
    def check_env_file(self):
        """Check if .env file exists"""
        return (self.project_root / ".env").exists()
    
    def setup(self):
        """Run complete setup"""
        print("=" * 70)
        print("🚀 AgenticAscent - Quick Setup & Test Runner")
        print("=" * 70)
        
        # Step 1: Virtual Environment
        print("\n[STEP 1/4] Virtual Environment Setup")
        print("-" * 70)
        
        if self.check_venv():
            print("✓ Virtual environment already exists")
        else:
            if not self.run_command("python3 -m venv venv", "Creating virtual environment..."):
                print("❌ Failed to create virtual environment")
                return False
            print("✓ Virtual environment created")
        
        # Step 2: Install Dependencies
        print("\n[STEP 2/4] Install Dependencies")
        print("-" * 70)
        
        pip_cmd = ". venv/bin/activate && pip install -r requirements.txt -q" if sys.platform != "win32" else \
                  "venv\\Scripts\\activate && pip install -r requirements.txt -q"
        
        if not self.run_command(pip_cmd, "Installing dependencies..."):
            print("❌ Failed to install dependencies")
            return False
        print("✓ Dependencies installed")
        
        # Step 3: Environment Configuration
        print("\n[STEP 3/4] Environment Configuration")
        print("-" * 70)
        
        if self.check_env_file():
            print("✓ .env file exists")
            print("\n⚠️  Before testing, please ensure your .env file has:")
            print("   - TWILIO_ACCOUNT_SID")
            print("   - TWILIO_AUTH_TOKEN")
            print("   - TWILIO_WHATSAPP_NUMBER")
            print("   - SUPABASE_URL")
            print("   - SUPABASE_KEY")
        else:
            print("⚠️  .env file not found!")
            print("   Creating from template...")
            if (self.project_root / ".env.example").exists():
                subprocess.run("cp .env.example .env", shell=True, cwd=self.project_root)
                print("✓ Created .env from template")
                print("\n🔴 IMPORTANT: Edit .env file with your credentials:")
                print("   nano .env")
            else:
                print("❌ .env.example not found")
                return False
        
        # Step 4: Test Configuration
        print("\n[STEP 4/4] Test Configuration")
        print("-" * 70)
        print("\n✓ Setup complete!")
        
        print("\n" + "=" * 70)
        print("📋 NEXT STEPS - Choose one:")
        print("=" * 70)
        print("\n1️⃣  Test Database Connection:")
        print("   python test_db.py")
        print("\n2️⃣  Test Message Handler:")
        print("   python test_messages.py")
        print("\n3️⃣  Start Development Server:")
        print("   source venv/bin/activate")
        print("   python -m uvicorn app.main:app --reload")
        print("\n4️⃣  Start with ngrok (for WhatsApp testing):")
        print("   Terminal 1: ngrok http 8000")
        print("   Terminal 2: source venv/bin/activate && python -m uvicorn app.main:app --reload")
        print("   Terminal 3: Update Twilio webhook with ngrok URL")
        print("\n" + "=" * 70)
        
        return True

def main():
    setup = Setup()
    if setup.setup():
        print("\n✅ Setup complete! You're ready to test AgenticAscent\n")
        sys.exit(0)
    else:
        print("\n❌ Setup failed! Please check the errors above\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
