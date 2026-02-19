# Local Testing Guide for AgenticAscent

## 🧪 Quick Start Local Testing

### Step 1: Install Dependencies

```bash
# Navigate to project directory
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Mac/Linux
# or: venv\Scripts\activate  (On Windows)

# Install dependencies
pip install -r requirements.txt

# Install additional testing tools
pip install pytest pytest-asyncio httpx ngrok
```

### Step 2: Setup Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your credentials
nano .env  # or use your favorite editor
```

**Fill in these values:**
```env
# FastAPI Configuration
APP_NAME=AgenticAscent
DEBUG=True
HOST=0.0.0.0
PORT=8000

# Twilio Configuration (get from https://console.twilio.com)
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886

# Supabase Configuration (get from https://supabase.com)
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_anon_key_here
```

### Step 3: Setup Supabase Database (Free Tier)

1. **Create Supabase Account**
   - Go to https://supabase.com
   - Sign up with GitHub
   - Create new project
   - Wait for it to initialize

2. **Run SQL Queries**
   - In Supabase Dashboard, go to "SQL Editor"
   - Click "New query"
   - Copy-paste the SQL from the README.md file (Database Schema section)
   - Run all queries

3. **Get Credentials**
   - Go to Settings > API
   - Copy Project URL → `SUPABASE_URL`
   - Copy Anon Key → `SUPABASE_KEY`
   - Add to `.env`

### Step 4: Setup Twilio (Free Trial $15 credit)

1. **Create Twilio Account**
   - Go to https://www.twilio.com
   - Sign up for free
   - Verify your phone number
   - Get $15 free credit

2. **Enable WhatsApp Sandbox**
   - Go to https://console.twilio.com
   - Navigate to "Messaging" > "Channels" > "WhatsApp"
   - Click "Try it out"
   - You'll see a sandbox WhatsApp number (e.g., +1 415 523 8886)

3. **Get API Credentials**
   - Go to "Account" > "API keys & tokens"
   - Copy Account SID → `TWILIO_ACCOUNT_SID`
   - Copy Auth Token → `TWILIO_AUTH_TOKEN`
   - Add to `.env`

### Step 5: Run Application Locally

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Start the FastAPI server
python -m uvicorn app.main:app --reload

# You should see output like:
# INFO:     Uvicorn running on http://127.0.0.1:8000
# INFO:     Application startup complete
```

The app will be available at: **http://localhost:8000**

### Step 6: Test the API

Open another terminal (with venv activated) and test endpoints:

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Get stats
curl http://localhost:8000/api/v1/stats

# View all endpoints
curl http://localhost:8000/
```

---

## 🌐 Test WhatsApp Webhook with ngrok

### Install and Setup ngrok

```bash
# Install ngrok (Mac)
brew install ngrok

# Or download from: https://ngrok.com/download

# Authenticate (get free account at https://ngrok.com)
ngrok config add-authtoken YOUR_AUTH_TOKEN

# Start ngrok tunnel to your local app
ngrok http 8000

# You'll see output like:
# Forwarding                    https://abc123.ngrok.io -> http://localhost:8000
```

### Configure Twilio Webhook

1. **In Twilio Console**
   - Go to Messaging > WhatsApp > Sandbox Settings
   - Find "When a message comes in"
   - Change webhook URL to: `https://abc123.ngrok.io/api/v1/webhook/whatsapp`
   - Method: POST
   - Save

### Test by Sending WhatsApp Message

1. **In Twilio Sandbox Settings**, there's a number like `+1 415 523 8886`
2. **Send WhatsApp message** to that number with text: `Hi`
3. **Check your terminal** where FastAPI is running - you should see:
   ```
   INFO: Received message from +1234567890: Hi
   INFO: Message processed successfully
   ```

4. **Check WhatsApp** - you should receive a welcome message!

---

## 🧪 Run Unit Tests

```bash
# Run all tests
pytest

# Run tests with output
pytest -v

# Run specific test file
pytest tests/test_message_handler.py -v

# Run with coverage
pytest --cov=app tests/

# Run tests in watch mode
pytest --watch
```

---

## 📊 Test Database Connection

Create a test file to verify Supabase connection:

```bash
# Create test script
cat > test_db.py << 'EOF'
#!/usr/bin/env python3
import sys
from app.services.database import db

try:
    print("Testing Supabase connection...")
    
    # Test 1: Get active users
    active_users = db.get_active_users()
    print(f"✓ Connected! Found {len(active_users)} active users")
    
    # Test 2: Create test user
    test_user = db.create_user("+919876543210", "Test User")
    print(f"✓ Created user: {test_user['phone_number']}")
    
    # Test 3: Retrieve user
    user = db.get_user("+919876543210")
    print(f"✓ Retrieved user: {user['name']} (Day {user['current_day']})")
    
    # Test 4: Update user
    db.update_user(user['id'], {"current_day": 2})
    updated = db.get_user_by_id(user['id'])
    print(f"✓ Updated user to day: {updated['current_day']}")
    
    print("\n✅ All database tests passed!")
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    sys.exit(1)
EOF

# Run the test
python test_db.py
```

---

## 🤖 Test Message Handler

Create a test script for message processing:

```bash
# Create message test script
cat > test_messages.py << 'EOF'
#!/usr/bin/env python3
from app.services.message_handler import message_handler

# Test 1: New user registration
print("Test 1: Register new user with 'Hi'")
result = message_handler.process_incoming_message("+919876543210", "Hi")
print(f"Result: {result}\n")

# Test 2: Start learning journey
print("Test 2: User starts learning")
result = message_handler.process_incoming_message("+919876543210", "Start my learning journey")
print(f"Result: {result}\n")

# Test 3: Mark as completed
print("Test 3: User marks topics as completed")
result = message_handler.process_incoming_message("+919876543210", "Completed")
print(f"Result: {result}\n")

# Test 4: Get progress
print("Test 4: User checks progress")
result = message_handler.process_incoming_message("+919876543210", "Progress")
print(f"Result: {result}\n")

print("✅ All message tests completed!")
EOF

# Run the test
python test_messages.py
```

---

## 🐳 Test with Docker Locally

### Build and Run Docker Image

```bash
# Build the Docker image
docker build -t agentic-ascent:latest .

# Run with environment variables
docker run -p 8000:8000 \
  -e TWILIO_ACCOUNT_SID=your_sid \
  -e TWILIO_AUTH_TOKEN=your_token \
  -e TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890 \
  -e SUPABASE_URL=your_url \
  -e SUPABASE_KEY=your_key \
  agentic-ascent:latest

# Or with docker-compose
docker-compose up -d

# View logs
docker-compose logs -f app

# Stop
docker-compose down
```

---

## 📱 Postman Testing

### Import Collection

Create a Postman collection to test endpoints:

```json
{
  "info": {
    "name": "AgenticAscent API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Health Check",
      "request": {
        "method": "GET",
        "url": "{{base_url}}/api/v1/health"
      }
    },
    {
      "name": "Get Stats",
      "request": {
        "method": "GET",
        "url": "{{base_url}}/api/v1/stats"
      }
    },
    {
      "name": "Get User",
      "request": {
        "method": "GET",
        "url": "{{base_url}}/api/v1/users/+919876543210"
      }
    },
    {
      "name": "Simulate WhatsApp Message",
      "request": {
        "method": "POST",
        "url": "{{base_url}}/api/v1/webhook/whatsapp",
        "body": {
          "mode": "formdata",
          "formdata": [
            {"key": "From", "value": "whatsapp:+919876543210"},
            {"key": "Body", "value": "Hi"}
          ]
        }
      }
    }
  ],
  "variable": [
    {"key": "base_url", "value": "http://localhost:8000"}
  ]
}
```

---

## 🔍 Debugging Tips

### View Logs in Real-time

```bash
# Terminal 1: Run application
python -m uvicorn app.main:app --reload --log-level debug

# Terminal 2: Tail logs
tail -f logs/app.log

# Filter logs
tail -f logs/app.log | grep ERROR
tail -f logs/app.log | grep "Database"
```

### Add Debug Prints

```python
# In app/services/message_handler.py
logger.debug(f"Processing message: {message_body}")
logger.debug(f"User found: {user}")
logger.debug(f"Message routed to: {intent}")
```

### Test Environment Variables

```bash
# Check if .env is loaded
python -c "from config.settings import get_settings; s = get_settings(); print(f'SUPABASE_URL: {s.supabase_url}')"
```

---

## ✅ Testing Checklist

- [ ] Virtual environment created and activated
- [ ] Dependencies installed (pip install -r requirements.txt)
- [ ] .env file configured with real credentials
- [ ] Supabase tables created
- [ ] Database connection test passed
- [ ] Twilio credentials configured
- [ ] FastAPI server running locally
- [ ] Health endpoint responding
- [ ] ngrok tunnel configured and running
- [ ] Twilio webhook URL updated
- [ ] Test WhatsApp message sent and received
- [ ] Message handler processing correctly
- [ ] Database storing messages
- [ ] Scheduler jobs appearing in logs

---

## 🚀 Full Local Test Workflow

### Terminal 1: Start FastAPI
```bash
cd /Users/venkatesh/Desktop/Python\ Learning/AgenticAscent
source venv/bin/activate
python -m uvicorn app.main:app --reload
```

### Terminal 2: Start ngrok
```bash
ngrok http 8000
# Note the forwarding URL
```

### Terminal 3: Test Commands
```bash
# Copy ngrok URL to Twilio webhook first!

# Test health
curl http://localhost:8000/api/v1/health

# Test database
python test_db.py

# Test messages
python test_messages.py

# Watch logs
tail -f logs/app.log
```

### Terminal 4: Send WhatsApp Messages
1. Open WhatsApp on your phone
2. Send message to Twilio sandbox number
3. Receive response
4. Check logs in Terminal 1

---

## 🐛 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Activate venv: `source venv/bin/activate` |
| `SUPABASE_URL not configured` | Add to .env file and restart app |
| `Twilio error 401` | Check Account SID and Auth Token |
| `Webhook not receiving` | Check ngrok URL in Twilio console |
| `Database connection timeout` | Check SUPABASE_URL and KEY are correct |
| `Port 8000 already in use` | Kill process: `lsof -ti:8000 \| xargs kill -9` |
| `APScheduler not running` | Check logs for errors, verify timezone |

---

## 📚 Test Scenarios

### Scenario 1: New User Registration
```
1. Send "Hi" to WhatsApp bot
2. Bot registers user in database
3. Welcome message sent with curriculum overview
4. User appears in `users` table
```

### Scenario 2: Start Learning Journey
```
1. User sends "Start my learning journey"
2. Day 1 topics sent (2 topics)
3. Daily progress logged
4. Evening follow-up scheduled
```

### Scenario 3: Complete Topics
```
1. User sends "Completed"
2. Topics marked as completed
3. User advances to Day 2
4. Next day's topics shown
```

### Scenario 4: Incomplete Topics
```
1. User sends "Partial" or "Repeat"
2. Same day topics repeated next day
3. User stays on same day
4. Encouragement message sent
```

---

## 📈 Performance Testing

```bash
# Install load testing tool
pip install locust

# Create locustfile.py with test scenarios
# Run: locust -f locustfile.py --host=http://localhost:8000
```

---

Happy Testing! 🎉 Start with Terminal 1 & 2, then run tests in Terminal 3.
