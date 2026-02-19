# AgenticAscent - WhatsApp Learning Bot

A comprehensive WhatsApp-based learning platform for mastering Agentic AI, with automated daily lessons and evening follow-ups.

## 📋 Overview

AgenticAscent is an intelligent WhatsApp bot that guides users through a complete 25-day curriculum covering 50 topics on Agentic AI. The bot:

- 📱 Registers users when they first message "Hi"
- 📚 Sends 2 daily topics at 9 AM (UTC)
- 📝 Sends evening follow-ups at 6 PM (UTC) to check completion
- 🔄 Repeats incomplete topics the next day
- 📊 Tracks progress in Supabase PostgreSQL database
- 🎓 Provides comprehensive learning roadmap from basics to production

## 🎯 Curriculum Highlights

**25 Days | 50 Topics | End-to-End Agentic AI Journey**

- Days 1-5: Foundations & Core Concepts
- Days 6-10: ML, LLMs & Multi-Agent Systems
- Days 11-15: Frameworks & Advanced Architectures
- Days 16-20: Real-World Applications
- Days 21-25: Production, Optimization & Advanced Topics

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Twilio Account (for WhatsApp integration)
- Supabase Account (PostgreSQL database)
- A cloud server (Heroku, Railway, Render, etc.)

### Installation

1. **Clone/Download the project**
   ```bash
   cd AgenticAscent
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your credentials:
   ```
   TWILIO_ACCOUNT_SID=your_sid
   TWILIO_AUTH_TOKEN=your_token
   TWILIO_WHATSAPP_NUMBER=whatsapp:+1234567890
   SUPABASE_URL=https://your-project.supabase.co
   SUPABASE_KEY=your_anon_key
   ```

5. **Create Supabase Tables**
   
   Run these SQL queries in Supabase:
   
   ```sql
   -- Users Table
   CREATE TABLE users (
       id UUID PRIMARY KEY,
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
       id UUID PRIMARY KEY,
       user_id UUID REFERENCES users(id),
       topic_id INT NOT NULL,
       day INT NOT NULL,
       completed BOOLEAN DEFAULT TRUE,
       completed_at TIMESTAMP,
       created_at TIMESTAMP DEFAULT NOW(),
       updated_at TIMESTAMP DEFAULT NOW()
   );

   -- Daily Progress Table
   CREATE TABLE daily_progress (
       id UUID PRIMARY KEY,
       user_id UUID REFERENCES users(id),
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
       id UUID PRIMARY KEY,
       user_id UUID REFERENCES users(id),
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
   ```

6. **Run the application**
   ```bash
   python -m uvicorn app.main:app --reload
   ```
   
   Application will be available at `http://localhost:8000`

## 📡 Twilio Setup

1. **Create Twilio Account** at https://www.twilio.com
2. **Enable WhatsApp Sandbox** in Twilio Console
3. **Set Webhook URL** to: `https://your-deployed-url/api/v1/webhook/whatsapp`
4. **Copy credentials** to `.env` file

## 🌐 Deployment

### Deploy to Render.com (Free tier available)

1. **Create Render Account** at https://render.com
2. **Create New Web Service**
   - Connect GitHub repository
   - Select Python as runtime
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

3. **Add Environment Variables**
   - Add all variables from `.env` file

4. **Deploy** - Render will automatically deploy

### Deploy to Railway.app

1. **Create Railway Account** at https://railway.app
2. **Connect GitHub** or use CLI
3. **Set environment variables** in Railway dashboard
4. **Deploy** - Railway handles it automatically

### Deploy to Heroku (Paid after free tier ends)

```bash
heroku login
heroku create your-app-name
heroku config:set TWILIO_ACCOUNT_SID=your_sid
# ... set all env vars
git push heroku main
```

## 📚 API Endpoints

### Webhook
- `POST /api/v1/webhook/whatsapp` - Receive WhatsApp messages

### Health & Status
- `GET /api/v1/health` - Health check
- `GET /api/v1/stats` - Platform statistics

### User Management
- `GET /api/v1/users/{phone_number}` - Get user info
- `GET /api/v1/users/{user_id}/progress` - Get user progress
- `POST /api/v1/users/{user_id}/send-followup` - Send manual follow-up

## 💬 User Commands

Users can interact with the bot using these commands:

| Command | Description |
|---------|-------------|
| `Hi` | Register as new user |
| `Start my learning journey` | Begin course |
| `Lesson` | Get today's topics |
| `Completed` | Mark day as completed |
| `Partial` | Mark partial completion |
| `Repeat` | Repeat today's topics |
| `Progress` | View learning progress |
| `Pause` | Pause the course |
| `Resume` | Resume the course |
| `Help` | Show help message |

## 🔄 Automation Flow

### Morning (9 AM UTC)
1. Bot fetches all active users
2. Retrieves each user's current day
3. Sends 2 daily topics with resources
4. Logs daily progress in database

### Evening (6 PM UTC)
1. Bot sends follow-up messages
2. Asks about completion status
3. Records user response

### Completion Logic
- **If Completed**: Advance to next day, send congratulations
- **If Partial/Repeat**: Keep same day, send encouragement
- **If Course Finished**: Send graduation message

## 📊 Database Schema

### Users Table
- Stores user information and enrollment status
- Tracks current day in curriculum
- Records enrollment and last message timestamps

### Topic Completions Table
- Logs each topic completion
- Tracks completion status per user per day
- Maintains completion timestamps

### Daily Progress Table
- Records daily lesson assignments
- Tracks topic completion for each day
- Stores follow-up timing and user responses

### Message Logs Table
- Maintains audit trail of all messages
- Logs both incoming and outgoing messages
- Tracks message types and content

## 🛠️ Project Structure

```
AgenticAscent/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── models/
│   │   └── schemas.py       # Pydantic models
│   ├── routes/
│   │   └── whatsapp_routes.py # API endpoints
│   └── services/
│       ├── database.py      # Supabase operations
│       ├── whatsapp.py      # Twilio messaging
│       ├── message_handler.py # Message routing
│       └── scheduler.py     # Automated tasks
├── config/
│   └── settings.py          # Configuration management
├── data/
│   └── curriculum.py        # 50-topic curriculum
├── requirements.txt         # Dependencies
├── .env.example            # Environment template
└── README.md               # This file
```

## 🧠 Curriculum Overview

The curriculum is divided into 5 phases:

**Phase 1: Foundations (Days 1-5)**
- What is Agentic AI
- Core components
- Architecture patterns
- Environment modeling
- Knowledge representation

**Phase 2: Intelligence (Days 6-10)**
- Reasoning mechanisms
- Planning & decision making
- Machine learning
- Deep reinforcement learning
- Multi-agent systems

**Phase 3: Frameworks (Days 11-15)**
- LangChain agents
- AutoGen framework
- CrewAI orchestration
- RAG systems
- Advanced reasoning

**Phase 4: Applications (Days 16-20)**
- Customer service agents
- Code generation
- Data analysis
- Research agents
- Domain-specific applications

**Phase 5: Production (Days 21-25)**
- Performance optimization
- Scalability
- Monitoring & observability
- Ethical considerations
- Capstone project

## 🔐 Security Notes

1. **Never commit `.env`** file with real credentials
2. **Use environment variables** for all sensitive data
3. **Enable Row Level Security (RLS)** in Supabase
4. **Validate all inputs** before processing
5. **Rate limit webhook** to prevent abuse
6. **Rotate tokens regularly** (Twilio & Supabase)

## 📈 Monitoring

Monitor your bot with these metrics:

- Total active users
- Daily message volume
- Completion rates per day
- Average course duration
- Error rates and logs

Check logs at:
```bash
# View application logs
tail -f logs/app.log

# For cloud deployments
# Render: Dashboard > Service > Logs
# Railway: Dashboard > Deployment > Logs
# Heroku: heroku logs --tail
```

## 🐛 Troubleshooting

### Messages not being received
- Check Twilio webhook URL is correct
- Verify webhook endpoint is accessible
- Check Twilio logs for errors

### Supabase connection fails
- Verify SUPABASE_URL and SUPABASE_KEY
- Check internet connectivity
- Ensure tables exist in database

### Scheduler not running
- Check application logs for errors
- Verify timezone settings
- Ensure APScheduler is installed

### Messages not sending
- Check Twilio account balance
- Verify phone number format
- Check rate limiting

## 📞 Support

For issues and questions:
1. Check logs for error messages
2. Review Twilio dashboard
3. Verify Supabase connection
4. Check environment variables

## 📝 License

This project is open source and available under the MIT License.

## 🎉 Future Enhancements

- [ ] Multi-language support
- [ ] Video content integration
- [ ] Quiz/assessment system
- [ ] Peer learning groups
- [ ] Mentorship matching
- [ ] Certificate generation
- [ ] Mobile app
- [ ] Community forum

---

**Happy Learning! 🚀**

For updates and more AI learning content, visit AgenticAscent.com
