# GitHub Setup Guide for AgenticAscent

## 🚀 Push to Different GitHub Account (Complete Guide)

This guide will help you push the AgenticAscent project to a GitHub account **different from your currently logged-in account**.

---

## 📋 Prerequisites

Before you start, you need:

1. ✅ The **new GitHub account** credentials (username & password/token)
2. ✅ The AgenticAscent project files on your local machine
3. ✅ Git installed on your Mac (`git --version` to check)

---

## Step 1: Create GitHub Repository

### Option A: Create in New Account (Recommended)

1. **Log out of current GitHub account**
   - Go to https://github.com
   - Click profile icon → Sign out

2. **Sign in with NEW account**
   - Go to https://github.com
   - Sign in with your different account credentials

3. **Create New Repository**
   - Click **+** icon → New repository
   - Set repository name: `agentic-ascent`
   - Add description: "WhatsApp learning bot for Agentic AI"
   - Choose: **Public** (or Private)
   - ✅ DO NOT initialize with README (we have one already)
   - Click **Create repository**

4. **Copy Repository URL**
   - You'll see: `https://github.com/your-new-username/agentic-ascent.git`
   - Keep this URL handy (you'll need it in Step 3)

---

## Step 2: Configure Git Credentials on Mac

You need to tell Git to use credentials for your NEW GitHub account. There are 3 methods:

### Method 1: Personal Access Token (Recommended) ⭐

This is the **safest and most recommended** method.

#### 1a. Create Personal Access Token on GitHub

1. Sign in to your **NEW GitHub account** at https://github.com
2. Go to **Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)**
3. Click **Generate new token** → **Generate new token (classic)**
4. Fill in:
   - **Token name**: `agentic-ascent-local`
   - **Expiration**: 90 days (or custom)
   - **Select scopes**: Check these boxes:
     - ✅ `repo` (Full control of private repositories)
     - ✅ `workflow` (Update GitHub Actions workflows)
     - ✅ `admin:repo_hook` (Full control of repository hooks)
5. Click **Generate token**
6. **Copy the token** (you'll only see it once!)
   - Keep it safe, you'll use it in the next step

#### 1b. Store Token in Mac Keychain

```bash
# Create a file to store credentials securely
cat > ~/.git-credentials-agentic << 'EOF'
https://YOUR-NEW-USERNAME:YOUR-TOKEN@github.com
EOF

# Set secure permissions
chmod 600 ~/.git-credentials-agentic

# Tell Git to use this credentials file
git config --global credential.helper store
```

#### 1c. Configure Git for This Project

```bash
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent

# Set Git config for THIS project only (local config)
git config --local user.name "Your New Name"
git config --local user.email "your-new-email@example.com"
git config --local credential.helper "cache --timeout=3600"

# Verify local config
git config --local --list
```

---

### Method 2: SSH Key Setup (Advanced but Most Secure)

If you prefer SSH (no password in plain text):

```bash
# 1. Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "your-new-email@example.com" -f ~/.ssh/github-agentic

# 2. Add to SSH agent
ssh-add ~/.ssh/github-agentic

# 3. Copy public key
cat ~/.ssh/github-agentic.pub

# 4. Add to GitHub:
# - Go to GitHub Settings → SSH and GPG keys → New SSH key
# - Paste the content from ~/.ssh/github-agentic.pub
# - Click Add SSH key

# 5. Configure Git to use SSH
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent
git config --local url."git@github.com:".insteadOf "https://github.com/"
```

---

### Method 3: Store Username & Password (Less Secure)

```bash
# Configure Git to use username/password for this project
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent

git config --local user.name "Your New Name"
git config --local user.email "your-new-email@example.com"
git config --local credential.helper store

# Next push will prompt for password
# Password will be stored in ~/.git-credentials
```

---

## Step 3: Initialize Git in Project & Push

### 3a. Navigate to Project

```bash
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent
```

### 3b. Check Current Git Status

```bash
git status
# If not initialized yet, you'll see: "fatal: not a git repository"
```

### 3c. Initialize Git Repository

```bash
# Initialize local repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: AgenticAscent WhatsApp learning bot"
```

### 3d. Add Remote Repository

Replace `YOUR-NEW-USERNAME` with your actual GitHub username:

```bash
# Add the remote repository URL from Step 1
git remote add origin https://github.com/YOUR-NEW-USERNAME/agentic-ascent.git

# Verify remote was added
git remote -v
# Should show:
# origin  https://github.com/YOUR-NEW-USERNAME/agentic-ascent.git (fetch)
# origin  https://github.com/YOUR-NEW-USERNAME/agentic-ascent.git (push)
```

### 3e. Push to GitHub

```bash
# First time push (set main branch as default)
git branch -M main
git push -u origin main

# You'll see:
# ✓ Counting objects: XX, done
# ✓ Compressing objects: done
# ✓ Writing objects: 100%
# ✓ [new branch] main -> origin/main
```

**That's it! Your project is now on GitHub! 🎉**

---

## Step 4: Verify on GitHub

1. Go to **https://github.com/YOUR-NEW-USERNAME/agentic-ascent**
2. You should see:
   - ✅ All your project files
   - ✅ Commit history
   - ✅ README.md displayed
   - ✅ Green "Code" button to clone

---

## 🔄 Future Updates (After Initial Push)

After you've pushed once, making updates is simple:

```bash
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent

# Make your changes to files...

# Stage changes
git add .

# Commit with message
git commit -m "Description of changes"

# Push to GitHub
git push
```

---

## 🆘 Troubleshooting

### Problem: "fatal: not a git repository"

**Solution:**
```bash
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent
git init
```

### Problem: "Authentication failed"

**Solution:**
```bash
# Clear stored credentials
git config --global --unset credential.helper
git credential-osxkeychain erase host=github.com

# Reconfigure with token method
git config --local user.name "Your Name"
git config --local user.email "your@email.com"
git config --local credential.helper store
```

### Problem: "origin already exists"

**Solution:**
```bash
# Remove existing remote
git remote remove origin

# Add correct remote
git remote add origin https://github.com/YOUR-NEW-USERNAME/agentic-ascent.git
```

### Problem: "Permission denied (publickey)"

**Solution (if using SSH):**
```bash
# Test SSH connection
ssh -T git@github.com

# If failed, add SSH key to agent
ssh-add ~/.ssh/github-agentic
```

### Problem: "fatal: refusing to merge unrelated histories"

**Solution:**
```bash
git pull origin main --allow-unrelated-histories
git push origin main
```

---

## 📱 Quick Copy-Paste Workflow

Here's the **exact commands to run** (replace placeholders):

```bash
# Step 1: Navigate to project
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent

# Step 2: Initialize Git
git init
git config --local user.name "YOUR NAME"
git config --local user.email "YOUR-EMAIL@gmail.com"
git config --local credential.helper store

# Step 3: Stage and commit
git add .
git commit -m "Initial commit: AgenticAscent WhatsApp learning bot"

# Step 4: Add remote (replace YOUR-NEW-USERNAME)
git remote add origin https://github.com/YOUR-NEW-USERNAME/agentic-ascent.git

# Step 5: Push to GitHub
git branch -M main
git push -u origin main

# Step 6: When prompted for password, use your Personal Access Token
# (Paste the token you created in Step 1)
```

---

## 🔐 Security Best Practices

1. ✅ **Use Personal Access Token** (not password)
2. ✅ **Set expiration** on token (90 days recommended)
3. ✅ **Regenerate token** periodically
4. ✅ **Never commit** .env file (already in .gitignore ✓)
5. ✅ **Keep token safe** (don't share or commit)
6. ✅ **Remove from Keychain** when done if using a shared Mac

To remove from Keychain:
```bash
git credential-osxkeychain erase
# Then press Ctrl+D when prompted
```

---

## 📚 Useful Git Commands for Management

```bash
# Check current branch
git branch

# Check commit history
git log --oneline -10

# Check status
git status

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes)
git reset --hard HEAD~1

# Change remote URL
git remote set-url origin https://github.com/NEW-USERNAME/agentic-ascent.git

# View remote URL
git remote -v

# Check configured user for this project
git config --local user.name
git config --local user.email
```

---

## ✅ Complete Verification Checklist

After pushing, verify everything:

- [ ] Repository exists at `https://github.com/YOUR-NEW-USERNAME/agentic-ascent`
- [ ] All files are visible in GitHub
- [ ] README.md shows correctly
- [ ] .env file is NOT in repository (should be in .gitignore)
- [ ] requirements.txt is visible
- [ ] app/ folder with all subfolders is visible
- [ ] Commit history shows your initial commit
- [ ] Green "Code" button works for cloning

---

## 🚀 Next Steps After GitHub Setup

Once pushed to GitHub:

1. **Clone to test**
   ```bash
   git clone https://github.com/YOUR-NEW-USERNAME/agentic-ascent.git
   cd agentic-ascent
   ```

2. **Deploy to cloud** (from DEPLOYMENT.md)
   - Connect Render to your GitHub repo
   - Connect Railway to your GitHub repo
   - Auto-deploy on every push!

3. **Collaborate**
   - Add collaborators in GitHub Settings
   - Enable branch protection
   - Use pull requests for changes

4. **Monitor**
   - Watch deployment logs
   - Track issues
   - See GitHub Actions (if added)

---

## 📞 Quick Support

If you get stuck:

1. Check **Troubleshooting** section above
2. Verify username in repository URL
3. Check token is valid (not expired)
4. Try SSH method if HTTPS fails
5. Check GitHub status: https://www.githubstatus.com

---

## 🎯 You're All Set!

Your AgenticAscent project is now ready to be pushed to GitHub with a different account. Follow the steps above and you'll have it live in minutes!

**Next immediate action:**
```bash
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent
git init
```

Then follow the rest of the workflow! 🚀
