#!/usr/bin/env python3
"""
Automated GitHub Setup Script for AgenticAscent
Pushes project to GitHub with a different account
"""

import subprocess
import sys
from pathlib import Path

class GitHubSetup:
    def __init__(self):
        self.project_root = Path(__file__).parent
        
    def run_command(self, cmd, description="", show_output=False):
        """Run shell command"""
        try:
            if description:
                print(f"\n▶️  {description}")
            if show_output:
                result = subprocess.run(cmd, shell=True, cwd=self.project_root)
            else:
                result = subprocess.run(cmd, shell=True, cwd=self.project_root, 
                                       capture_output=True, text=True)
            return result.returncode == 0, result.stdout, result.stderr
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return False, "", str(e)
    
    def setup_github(self):
        """Complete GitHub setup"""
        print("=" * 70)
        print("🚀 AgenticAscent - GitHub Setup for Different Account")
        print("=" * 70)
        
        # Step 1: Get user input
        print("\n[STEP 1/6] Collect GitHub Information")
        print("-" * 70)
        
        github_username = input("Enter your NEW GitHub username: ").strip()
        github_email = input("Enter your NEW GitHub email: ").strip()
        use_token = input("Use Personal Access Token? (y/n) [recommended: y]: ").strip().lower()
        
        if not github_username or not github_email:
            print("❌ Username and email are required!")
            return False
        
        # Step 2: Configure local Git
        print("\n[STEP 2/6] Configure Local Git Settings")
        print("-" * 70)
        
        success, _, _ = self.run_command(
            f'git config --local user.name "{github_username}"',
            f"Setting Git user name: {github_username}"
        )
        if not success:
            print("❌ Failed to set user name")
            return False
        print("✓ User name configured")
        
        success, _, _ = self.run_command(
            f'git config --local user.email "{github_email}"',
            f"Setting Git user email: {github_email}"
        )
        if not success:
            print("❌ Failed to set user email")
            return False
        print("✓ User email configured")
        
        # Step 3: Configure credential helper
        print("\n[STEP 3/6] Configure Credential Helper")
        print("-" * 70)
        
        if use_token == 'y':
            print("✓ Using Personal Access Token method")
            print("  (Token will be stored in ~/.git-credentials)")
            self.run_command(
                'git config --local credential.helper store',
                "Setting credential helper to 'store'"
            )
        else:
            print("✓ Will prompt for password on first push")
        
        # Step 4: Initialize Git repo
        print("\n[STEP 4/6] Initialize Git Repository")
        print("-" * 70)
        
        # Check if already initialized
        git_exists = (self.project_root / ".git").exists()
        if git_exists:
            print("✓ Git repository already initialized")
        else:
            success, _, _ = self.run_command("git init", "Initializing Git repository")
            if not success:
                print("❌ Failed to initialize Git")
                return False
            print("✓ Git repository initialized")
        
        # Step 5: Add files and commit
        print("\n[STEP 5/6] Commit Project Files")
        print("-" * 70)
        
        success, _, _ = self.run_command("git add .", "Adding all project files")
        if not success:
            print("❌ Failed to add files")
            return False
        print("✓ Files added")
        
        success, _, _ = self.run_command(
            'git commit -m "Initial commit: AgenticAscent WhatsApp learning bot"',
            "Creating initial commit"
        )
        if not success:
            # Might already have commits, that's OK
            print("ℹ️  Repository may already have commits (this is OK)")
        else:
            print("✓ Initial commit created")
        
        # Step 6: Add remote and push
        print("\n[STEP 6/6] Add Remote and Push to GitHub")
        print("-" * 70)
        
        repo_url = f"https://github.com/{github_username}/agentic-ascent.git"
        print(f"\nRepository URL: {repo_url}")
        print("\n⚠️  IMPORTANT: Make sure you've already created this repository on GitHub!")
        print("   If not, go to https://github.com/new and create it now.")
        print("   Name: agentic-ascent")
        print("   DO NOT initialize with README or .gitignore")
        
        proceed = input("\n✓ Repository created on GitHub? (y/n): ").strip().lower()
        if proceed != 'y':
            print("❌ Setup cancelled. Please create repository first.")
            return False
        
        # Check if remote already exists
        success, stdout, _ = self.run_command("git remote -v", show_output=False)
        if "origin" in stdout:
            print("\nℹ️  Remote 'origin' already exists. Updating...")
            self.run_command(
                f'git remote set-url origin "{repo_url}"',
                f"Updating remote URL"
            )
        else:
            success, _, _ = self.run_command(
                f'git remote add origin "{repo_url}"',
                f"Adding remote repository"
            )
            if not success:
                print("❌ Failed to add remote")
                return False
        print("✓ Remote configured")
        
        # Set main branch and push
        print("\n🔐 Setting up main branch...")
        self.run_command("git branch -M main", show_output=False)
        
        print("\n📤 Pushing to GitHub...")
        print("   (First time: you'll be prompted for credentials)")
        print("   (Paste your Personal Access Token as password)")
        success, stdout, stderr = self.run_command(
            "git push -u origin main",
            show_output=True
        )
        
        if not success:
            print(f"\n❌ Push failed!")
            if stderr:
                print(f"Error: {stderr}")
            return False
        
        print("✓ Repository pushed to GitHub!")
        
        return True
    
    def final_summary(self):
        """Show final summary"""
        print("\n" + "=" * 70)
        print("✅ GitHub Setup Complete!")
        print("=" * 70)
        
        success, stdout, _ = self.run_command("git remote -v", show_output=False)
        if success:
            lines = stdout.strip().split('\n')
            if lines:
                repo_url = lines[0].split('\t')[1].split(' ')[0]
                username = repo_url.split('/')[3]
                print(f"\n✓ Your repository is now on GitHub!")
                print(f"✓ URL: {repo_url}")
                print(f"✓ Username: {username}")
                print(f"\nView your project:")
                print(f"   https://github.com/{username}/agentic-ascent")
        
        print("\n📋 Next Steps:")
        print("   1. Visit your GitHub repository to verify files are there")
        print("   2. Deploy to cloud (Render, Railway, etc.) from DEPLOYMENT.md")
        print("   3. Set up your .env file with credentials")
        print("   4. Test locally with: python test_db.py")
        print("\n" + "=" * 70)


def main():
    setup = GitHubSetup()
    
    print("\n🔐 IMPORTANT: Log out of your current GitHub account first!")
    print("   Then sign in with your NEW account when prompted in terminal.\n")
    
    if setup.setup_github():
        setup.final_summary()
        print("\n✅ Setup successful! Your project is on GitHub! 🚀\n")
        sys.exit(0)
    else:
        print("\n❌ Setup failed! Check the errors above.\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
