# Deployment Guide for AgenticAscent

Complete step-by-step guide to deploy the WhatsApp learning bot to free cloud platforms.

## 🌐 Deployment Options

### Option 1: Render.com (Recommended - Free Tier Available)

#### Step 1: Prepare Your Code
```bash
# Initialize git repository (if not already done)
git init
git add .
git commit -m "Initial commit"

# Create GitHub repository and push
git remote add origin https://github.com/yourusername/agentic-ascent.git
git branch -M main
git push -u origin main
```

#### Step 2: Create Render Account
1. Go to https://render.com
2. Sign up with GitHub account
3. Create new Web Service
4. Connect your GitHub repository

#### Step 3: Configure Render Service
- **Runtime**: Python 3.11
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

#### Step 4: Add Environment Variables
In Render dashboard, go to Environment and add:
```
TWILIO_ACCOUNT_SID=your_sid_here
TWILIO_AUTH_TOKEN=your_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_key_here
DEBUG=False
```

#### Step 5: Set Twilio Webhook
1. Go to Twilio Console
2. Navigate to Messaging > WhatsApp Sandbox
3. Set webhook URL to: `https://your-render-app.onrender.com/api/v1/webhook/whatsapp`
4. Save

#### Step 6: Deploy
- Render will automatically deploy when you push to main branch
- View logs in Render dashboard

---

### Option 2: Railway.app (Simple & Fast)

#### Step 1: Create Railway Account
1. Go to https://railway.app
2. Sign up with GitHub
3. Create new project

#### Step 2: Connect GitHub
1. Click "Deploy from GitHub"
2. Select your repository
3. Railway will automatically detect Python project

#### Step 3: Add Environment Variables
In Railway dashboard:
1. Go to Variables
2. Add all environment variables from `.env`
3. Save

#### Step 4: Configure Build
Railway should auto-detect, but if needed:
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

#### Step 5: Get Deploy URL
- Railway provides a public URL automatically
- Set this URL in Twilio webhook settings

#### Step 6: Deploy
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login to Railway
railway login

# Link your project
railway link

# Deploy
railway up
```

---

### Option 3: PythonAnywhere (Free Tier Available)

#### Step 1: Create Account
1. Go to https://www.pythonanywhere.com
2. Sign up for free account

#### Step 2: Upload Code
1. Use web interface or Git
2. Upload all project files

#### Step 3: Set Up Virtual Environment
```bash
# In PythonAnywhere bash console
mkvirtualenv --python=/usr/bin/python3.11 agentic
pip install -r requirements.txt
```

#### Step 4: Configure WSGI
1. Go to Web tab
2. Create new web app
3. Select "Manual configuration"
4. Create WSGI file with FastAPI

#### Step 5: Add Environment Variables
In PythonAnywhere bash:
```bash
export TWILIO_ACCOUNT_SID=your_sid
export TWILIO_AUTH_TOKEN=your_token
export TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890
export SUPABASE_URL=https://your-project.supabase.co
export SUPABASE_KEY=your_key
```

---

## 🐳 Docker Deployment

### Local Testing with Docker

```bash
# Build Docker image
docker build -t agentic-ascent .

# Run with environment variables
docker run -p 8000:8000 \
  -e TWILIO_ACCOUNT_SID=your_sid \
  -e TWILIO_AUTH_TOKEN=your_token \
  -e TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890 \
  -e SUPABASE_URL=https://your-project.supabase.co \
  -e SUPABASE_KEY=your_key \
  agentic-ascent
```

### Docker Compose (Local)

```bash
# Copy .env.example to .env and update values
cp .env.example .env

# Start services
docker-compose up -d

# View logs
docker-compose logs -f app

# Stop services
docker-compose down
```

---

## 🚀 Pre-Deployment Checklist

Before deploying to production:

- [ ] Create `.env` file with all credentials
- [ ] Test locally with `uvicorn app.main:app --reload`
- [ ] Create Supabase account and tables
- [ ] Create Twilio account and enable WhatsApp
- [ ] Test WhatsApp webhook locally with ngrok
- [ ] Push code to GitHub
- [ ] Set up cloud platform account
- [ ] Configure environment variables in cloud
- [ ] Deploy and test webhook
- [ ] Monitor logs for errors

---

## 📱 Twilio Setup (Complete)

### 1. Create Twilio Account
- Go to https://www.twilio.com/console
- Sign up for free account ($15 credit)
- Verify your phone number

### 2. Enable WhatsApp Sandbox
- In Twilio Console, go to **Messaging > Channels > WhatsApp**
- Click "Try it out"
- Note your sandbox number (e.g., `+1 415 523 8886`)

### 3. Get API Credentials
- Go to **Account Settings**
- Copy your **Account SID** and **Auth Token**
- Add to `.env`:
  ```
  TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
  TWILIO_AUTH_TOKEN=your_auth_token_here
  TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
  ```

### 4. Set Webhook URL
- In WhatsApp Sandbox settings
- Set "When a message comes in" webhook to:
  ```
  https://your-deployed-url.com/api/v1/webhook/whatsapp
  ```
- Method: POST

### 5. Test Webhook
- Send test message to Twilio WhatsApp number
- Check logs for received message
- Verify response is sent back

---

## 🗄️ Supabase Setup (Complete)

### 1. Create Supabase Project
- Go to https://supabase.com
- Sign up with GitHub
- Create new project
- Choose region closest to you
- Wait for project to be ready

### 2. Create Tables
In Supabase SQL Editor, run:

```sql
-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Users Table
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    phone_number VARCHAR(20) UNIQUE NOT NULL,
    name VARCHAR(100),
    current_day INT DEFAULT 1,
    status VARCHAR(20) DEFAULT 'active',
    enrolled_at TIMESTAMP DEFAULT NOW(),
    last_message_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Topic Completions Table
CREATE TABLE topic_completions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    topic_id INT NOT NULL,
    day INT NOT NULL,
    completed BOOLEAN DEFAULT TRUE,
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Daily Progress Table
CREATE TABLE daily_progress (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    day INT NOT NULL,
    topic_1_id INT NOT NULL,
    topic_2_id INT NOT NULL,
    topic_1_completed BOOLEAN DEFAULT FALSE,
    topic_2_completed BOOLEAN DEFAULT FALSE,
    message_sent_at TIMESTAMP,
    follow_up_sent_at TIMESTAMP,
    user_response VARCHAR(100),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Message Logs Table
CREATE TABLE message_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    message_type VARCHAR(50),
    message_body TEXT,
    direction VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Create indexes for performance
CREATE INDEX idx_users_phone ON users(phone_number);
CREATE INDEX idx_users_status ON users(status);
CREATE INDEX idx_completions_user ON topic_completions(user_id, day);
CREATE INDEX idx_progress_user ON daily_progress(user_id, day);
CREATE INDEX idx_logs_user ON message_logs(user_id);

-- Enable Row Level Security (Optional - for production)
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE topic_completions ENABLE ROW LEVEL SECURITY;
ALTER TABLE daily_progress ENABLE ROW LEVEL SECURITY;
ALTER TABLE message_logs ENABLE ROW LEVEL SECURITY;
```

### 3. Get API Credentials
- Go to **Settings > API**
- Copy your **Project URL** and **Anon Key**
- Add to `.env`:
  ```
  SUPABASE_URL=https://your-project.supabase.co
  SUPABASE_KEY=your_anon_key_here
  ```

### 4. Test Connection
```bash
# In Python
from app.services.database import db

# This will test the connection
user = db.get_active_users()
print(f"Connection successful! {len(user)} active users")
```

---

## 🔍 Testing Webhook Locally

### Using ngrok

```bash
# Install ngrok
brew install ngrok  # Mac
# or download from https://ngrok.com

# Start ngrok tunnel
ngrok http 8000

# Copy forwarding URL (e.g., https://xxx.ngrok.io)

# Set in Twilio webhook:
# https://xxx.ngrok.io/api/v1/webhook/whatsapp

# Run app locally
python -m uvicorn app.main:app --reload

# Test by sending WhatsApp message to Twilio sandbox
```

---

## 📊 Monitoring & Debugging

### View Logs

**Render.com:**
- Dashboard > Service > Logs
- Real-time log streaming

**Railway.app:**
- Dashboard > Deployments > View Logs
- Container logs available

**Local:**
```bash
# View all logs
tail -f logs/app.log

# Filter by level
tail -f logs/app.log | grep ERROR
```

### Common Issues

**Issue: Webhook not receiving messages**
- Check webhook URL is accessible
- Verify POST endpoint
- Check Twilio logs in console

**Issue: Supabase connection error**
- Verify credentials in `.env`
- Check tables exist in database
- Test connection with test script

**Issue: Scheduler not running**
- Check APScheduler is installed
- Verify timezone settings
- Check application logs

---

## 💰 Cost Estimate

| Service | Free Tier | Cost |
|---------|-----------|------|
| Render.com | $0-7/month | $7 start |
| Railway.app | $5/month | $5 start |
| Supabase | Generous free tier | $25+/month |
| Twilio | $15 credit | $0.0075/msg |
| **Total** | **~$5-10/month** | **~$30+/month** |

---

## 🎯 Next Steps After Deployment

1. **Monitor Performance**
   - Check active users
   - Monitor message delivery
   - Track error rates

2. **Optimize**
   - Adjust scheduler times for timezone
   - Implement caching if needed
   - Monitor database queries

3. **Scale**
   - Add more cloud capacity if needed
   - Implement message queue for high volume
   - Consider CDN for static assets

4. **Improve**
   - Add analytics dashboard
   - Implement feedback system
   - Add more features

---

## 📞 Support & Help

**Render Support:** https://render.com/docs
**Railway Docs:** https://docs.railway.app
**Twilio Docs:** https://www.twilio.com/docs
**Supabase Docs:** https://supabase.com/docs

---

Happy Deploying! 🚀
