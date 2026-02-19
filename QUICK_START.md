# Quick Start Guide - Local Testing

## 🚀 Fastest Way to Start Testing (5 minutes)

### Step 1: Activate Virtual Environment
```bash
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Setup Environment File
```bash
# Copy template
cp .env.example .env

# Edit with your credentials (get from Twilio & Supabase)
nano .env
```

**Fill in these values in .env:**
```
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_anon_key_here
```

### Step 4: Create Database Tables
Go to https://supabase.com → SQL Editor and run:

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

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

CREATE TABLE message_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    message_type VARCHAR(50),
    message_body TEXT,
    direction VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_phone ON users(phone_number);
CREATE INDEX idx_users_status ON users(status);
CREATE INDEX idx_completions_user ON topic_completions(user_id, day);
CREATE INDEX idx_progress_user ON daily_progress(user_id, day);
CREATE INDEX idx_logs_user ON message_logs(user_id);
```

---

## 🧪 Run Tests (3 Different Levels)

### Level 1: Test Database Connection ⚡
```bash
source venv/bin/activate
python test_db.py
```
**Expected Output:**
```
✓ Connected to Supabase! Found 0 active users
✓ Created user: +919876543210
✓ Retrieved user: Test Learner (Day 1)
✓ Updated current_day to: 3
✓ Logged daily progress for day 3
✓ Logged message
✅ All database tests PASSED!
```

### Level 2: Test Message Handler 🤖
```bash
source venv/bin/activate
python test_messages.py
```
**Expected Output:**
```
✓ New user registered and welcome message queued
✓ Learning journey started, daily topics queued
✓ Today's lesson sent
✓ Progress report sent
✓ Topics marked as completed, user advanced
✅ All message handler tests PASSED!
```

### Level 3: Full Local Server with ngrok 🌐

**Terminal 1 - Start API Server:**
```bash
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent
source venv/bin/activate
python -m uvicorn app.main:app --reload
```
Should show:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

**Terminal 2 - Start ngrok tunnel:**
```bash
# Install if needed: brew install ngrok
ngrok http 8000
```
Should show:
```
Forwarding     https://xxxx-xxxx-xxxx.ngrok.io -> http://localhost:8000
```

**Terminal 3 - Test the API:**
```bash
# Health check
curl http://localhost:8000/api/v1/health

# Should return:
# {"status":"healthy","message":"AgenticAscent WhatsApp Bot is running"}

# Get stats
curl http://localhost:8000/api/v1/stats
```

**Terminal 4 - Send WhatsApp Test Message:**
1. Go to https://www.twilio.com/console
2. Messaging > WhatsApp > Sandbox Settings
3. Copy your WhatsApp sandbox number
4. Update webhook URL: `https://xxxx-xxxx-xxxx.ngrok.io/api/v1/webhook/whatsapp`
5. Save
6. Send WhatsApp message to sandbox number with text: "Hi"
7. **Check Terminal 1 for logs and incoming message!**

---

## 📋 Complete Testing Checklist

Before testing:

- [ ] `source venv/bin/activate` - Virtual environment activated
- [ ] `pip install -r requirements.txt` - All dependencies installed
- [ ] `.env` file exists with 5 credentials filled
- [ ] Supabase project created and all 4 tables created
- [ ] Twilio account with WhatsApp sandbox enabled

Run tests in this order:

- [ ] `python test_db.py` - Database connection works
- [ ] `python test_messages.py` - Message handler works
- [ ] Start server with `python -m uvicorn app.main:app --reload`
- [ ] Start ngrok with `ngrok http 8000`
- [ ] Update Twilio webhook to ngrok URL
- [ ] Send WhatsApp test message
- [ ] Verify message appears in Terminal 1 logs
- [ ] Check user appears in Supabase users table

---

## 🎯 Test Scenarios to Try

### Scenario 1: New User Registration
```
Action: Send "Hi" via WhatsApp
Expected: Welcome message with curriculum overview
Database: User created in users table with current_day=1
Logs: "New user registered: +919876543210"
```

### Scenario 2: Start Learning Journey
```
Action: Send "Start my learning journey"
Expected: Day 1 topics sent (2 topics with resources)
Database: Daily progress logged for day 1
Logs: "Learning journey started for user {user_id}"
```

### Scenario 3: Check Progress
```
Action: Send "Progress"
Expected: Progress report showing day 1/25 and 4% complete
Database: Message logged
Logs: "Progress report sent"
```

### Scenario 4: Mark Topics Completed
```
Action: Send "Completed"
Expected: Congratulations message, user advanced to day 2
Database: Topic completions logged, current_day updated to 2
Logs: "User advanced from day 1 to day 2"
```

### Scenario 5: Repeat Topics
```
Action: Send "Repeat"
Expected: Encouragement message, same day topics available
Database: Daily progress updated
Logs: "Topics will repeat tomorrow"
```

---

## 🔧 Troubleshooting

### Issue: ModuleNotFoundError: No module named 'fastapi'
**Solution:**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: "SUPABASE_URL not configured"
**Solution:**
- Check `.env` file exists
- Verify `SUPABASE_URL` and `SUPABASE_KEY` are filled
- Restart server: `Ctrl+C` and run again

### Issue: "Twilio error 401 Unauthorized"
**Solution:**
- Check `TWILIO_ACCOUNT_SID` is correct (starts with AC)
- Check `TWILIO_AUTH_TOKEN` is correct
- Go to https://console.twilio.com and copy fresh credentials

### Issue: "Port 8000 already in use"
**Solution:**
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9
```

### Issue: Webhook not receiving messages
**Solution:**
1. Verify ngrok URL is in Twilio webhook (without trailing slash)
2. Check Twilio logs in Console
3. Make sure you're sending to Twilio sandbox number
4. Check Terminal 1 (FastAPI) shows incoming message

### Issue: "Database connection timeout"
**Solution:**
```bash
# Verify connection with:
python -c "from app.services.database import db; print('✓ Connected' if db.get_active_users() is not None else '✗ Failed')"
```

---

## 📊 What Happens When You Send a Message

```
📱 User sends "Hi" to Twilio WhatsApp number
         ↓
🔗 Twilio receives message
         ↓
📤 Twilio sends POST to webhook (ngrok URL)
         ↓
🚀 FastAPI /api/v1/webhook/whatsapp receives request
         ↓
🤖 MessageHandler.process_incoming_message() called
         ↓
💾 Database: Create new user in 'users' table
         ↓
📝 WhatsApp.send_welcome_message() triggered
         ↓
📞 Twilio sends response back to user
         ↓
📊 Database: Log message in 'message_logs' table
         ↓
✅ Message processed (check Terminal 1 logs!)
```

---

## ✨ Pro Testing Tips

### 1. Watch Logs in Real-time
```bash
# Terminal 3 (separate)
tail -f logs/app.log | grep "Received\|processed\|ERROR"
```

### 2. Test Without WhatsApp (Direct Python)
```bash
python
>>> from app.services.message_handler import message_handler
>>> message_handler.process_incoming_message("+919999999999", "Hi")
True
>>> exit()
```

### 3. Debug Mode with More Logs
```bash
python -m uvicorn app.main:app --reload --log-level debug
```

### 4. Check Database in Real-time
1. Open https://supabase.com dashboard
2. Go to your project
3. Click "users" table → see new users appear instantly
4. Click "message_logs" table → see messages as they arrive

### 5. Test Different Commands
```bash
# These are the commands users can send:
"Hi"                          # Register
"Start my learning journey"   # Begin course
"Lesson" or "Topic"          # Get today's lesson
"Completed"                   # Mark day as done
"Partial"                     # Partial completion
"Repeat"                      # Repeat today
"Progress"                    # Check progress
"Pause"                       # Pause course
"Resume"                      # Resume course
"Help"                        # Get help
```

---

## 🚀 Full Testing Workflow

```bash
# TERMINAL 1: Start FastAPI Server
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent
source venv/bin/activate
python -m uvicorn app.main:app --reload

# TERMINAL 2: Start ngrok Tunnel
ngrok http 8000

# TERMINAL 3: Copy ngrok URL
# Take the https://xxxx-xxxx.ngrok.io from Terminal 2

# TERMINAL 4: Update Twilio
# Go to Twilio Console > Messaging > WhatsApp > Sandbox Settings
# Update webhook: https://xxxx-xxxx.ngrok.io/api/v1/webhook/whatsapp
# Save changes

# TERMINAL 5: Send WhatsApp Message
# Open WhatsApp
# Send message to Twilio sandbox number (shown in console)
# Message: "Hi"

# BACK TO TERMINAL 1: Check logs
# Should show: "Received message from +1234567890: Hi"
# Should show: "Message processed successfully"

# CHECK SUPABASE:
# Go to Dashboard > users table
# New user should appear with your phone number
```

---

## 📈 Performance Metrics to Monitor

When testing, check these:

| Metric | Expected | Command |
|--------|----------|---------|
| Server startup time | < 5 seconds | Check Terminal 1 |
| Message processing | < 2 seconds | Check logs timestamp |
| Database write | < 1 second | Check Supabase lag |
| Webhook response | 200 status | Check Twilio logs |
| Active users | Increases | `curl localhost:8000/api/v1/stats` |

---

## ✅ Success Indicators

You'll know everything works when:

✅ `python test_db.py` passes  
✅ `python test_messages.py` passes  
✅ Server starts without errors  
✅ ngrok shows "Forwarding" URL  
✅ Twilio webhook shows green checkmark  
✅ WhatsApp message received and logged  
✅ User appears in Supabase database  
✅ Logs show message processing  
✅ Response sent back to WhatsApp  
✅ All 4 tables have data  

---

## 🎓 Next Steps After Local Testing

1. **Deploy to Cloud**
   - Follow DEPLOYMENT.md
   - Choose Render.com, Railway, or PythonAnywhere

2. **Monitor in Production**
   - Watch cloud logs
   - Check database for growth
   - Monitor API endpoints

3. **Add Features**
   - Customize messages
   - Add analytics
   - Implement feedback system

---

## 📞 Quick Reference

| Command | Purpose |
|---------|---------|
| `source venv/bin/activate` | Activate virtual environment |
| `pip install -r requirements.txt` | Install dependencies |
| `python test_db.py` | Test database connection |
| `python test_messages.py` | Test message handling |
| `python -m uvicorn app.main:app --reload` | Start development server |
| `ngrok http 8000` | Start webhook tunnel |
| `curl http://localhost:8000/api/v1/health` | Check server health |
| `tail -f logs/app.log` | Watch logs |
| `lsof -ti:8000 \| xargs kill -9` | Kill port 8000 |

---

## 🎉 You're All Set!

Start testing now:

1. **Right now:** `python test_db.py` (5 seconds)  
2. **Next:** `python test_messages.py` (10 seconds)  
3. **Then:** Full ngrok testing (detailed above)  

All files are ready, documentation is complete, and the app is fully functional!

**Happy Testing! 🚀**
