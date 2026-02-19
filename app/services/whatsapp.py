import logging
from twilio.rest import Client
from config.settings import get_settings
from data.curriculum import get_daily_topics, get_topic_by_id

logger = logging.getLogger(__name__)


class WhatsAppService:
    def __init__(self):
        settings = get_settings()
        self.client = Client(settings.twilio_account_sid, settings.twilio_auth_token)
        self.whatsapp_number = settings.twilio_whatsapp_number

    def send_message(self, to_phone: str, message_body: str) -> bool:
        """Send a WhatsApp message"""
        try:
            message = self.client.messages.create(
                from_=self.whatsapp_number,
                body=message_body,
                to=f"whatsapp:{to_phone}"
            )
            logger.info(f"Message sent to {to_phone}: {message.sid}")
            return True
        except Exception as e:
            logger.error(f"Error sending message: {str(e)}")
            return False

    def send_welcome_message(self, to_phone: str, user_name: str) -> bool:
        """Send welcome message with curriculum roadmap"""
        welcome_msg = f"""
🎓 Welcome to AgenticAscent, {user_name}! 🤖

You're about to embark on an exciting journey into the world of Agentic AI. Our comprehensive curriculum will guide you through 50 topics over 25 days, covering everything from AI basics to building production-ready agents.

📚 *Course Overview:*
• 25 days of learning (2 topics per day)
• From fundamentals to advanced topics
• Real-world applications and frameworks
• Hands-on implementation guides

To get started, reply with: *"Start my learning journey"*

Or ask "Help" for more options.
"""
        return self.send_message(to_phone, welcome_msg)

    def send_daily_topics(self, to_phone: str, day: int) -> bool:
        """Send daily topics for learning"""
        try:
            daily_content = get_daily_topics(day)
            if not daily_content:
                logger.error(f"No curriculum for day {day}")
                return False

            topics = daily_content["topics"]
            topic_1 = topics[0]
            topic_2 = topics[1]

            message = f"""
📖 *Day {day}: Today's Learning Topics*

*Topic 1: {topic_1['title']}*
Duration: {topic_1['duration']}
Description: {topic_1['description']}

Key points to cover:
"""
            for idx, resource in enumerate(topic_1['resources'], 1):
                message += f"\n{idx}. {resource}"

            message += f"""

---

*Topic 2: {topic_2['title']}*
Duration: {topic_2['duration']}
Description: {topic_2['description']}

Key points to cover:
"""
            for idx, resource in enumerate(topic_2['resources'], 1):
                message += f"\n{idx}. {resource}"

            message += """

---

Take your time to learn and understand these concepts. You'll receive a follow-up message this evening to check on your progress.

Happy Learning! 🚀
"""
            return self.send_message(to_phone, message)
        except Exception as e:
            logger.error(f"Error sending daily topics: {str(e)}")
            return False

    def send_follow_up_message(self, to_phone: str, day: int) -> bool:
        """Send evening follow-up message"""
        follow_up_msg = f"""
📝 *Evening Check-in - Day {day}*

I hope you've had a great learning session today! 

How was your learning experience with today's topics?

Please reply with one of the following:
✅ *"Completed"* - I've finished both topics
⏳ *"Partial"* - I've done some but not all
🔄 *"Repeat"* - I need to review these topics again tomorrow
❓ *"Help"* - I need clarification on something

Your response helps us personalize your learning journey!
"""
        return self.send_message(to_phone, follow_up_msg)

    def send_progress_summary(self, to_phone: str, day: int, completed: bool) -> bool:
        """Send progress summary"""
        if completed:
            summary = f"""
🎉 *Excellent Progress!*

You've successfully completed Day {day} of the Agentic AI curriculum! Keep up the momentum.

Tomorrow's topics are ready for you. Reply with *"Start"* whenever you're ready to continue!
"""
        else:
            summary = f"""
📌 *Day {day} - Topics Repeated*

No worries! We're repeating today's topics so you can have more time to master them.

The same two topics will be available again tomorrow. Take your time and let us know when you're ready to move forward!
"""
        return self.send_message(to_phone, summary)

    def send_error_message(self, to_phone: str) -> bool:
        """Send error/help message"""
        help_msg = """
👋 *AgenticAscent Help*

I didn't understand that. Here are the commands you can use:

📚 *"Start"* - Start your learning journey
📖 *"Lesson"* - Get today's lesson
📊 *"Progress"* - View your progress
⏸️ *"Pause"* - Pause your course
▶️ *"Resume"* - Resume your course
❓ *"Help"* - Show this help message

Reply with any of these commands!
"""
        return self.send_message(to_phone, help_msg)

    def send_course_completion(self, to_phone: str) -> bool:
        """Send course completion message"""
        completion_msg = """
🏆 *Congratulations!*

You've successfully completed the entire Agentic AI curriculum! 🎓

You've mastered 50 topics spanning from fundamentals to advanced agent systems. You're now equipped with comprehensive knowledge of:
✅ Core concepts of Agentic AI
✅ Architecture and design patterns
✅ Machine learning and reinforcement learning
✅ LLM-based agents
✅ Production deployment
✅ Real-world applications

What's next?
- Revisit any topics for deeper learning
- Build a capstone project
- Join our community of learners

Thank you for your commitment to learning! 🚀
"""
        return self.send_message(to_phone, completion_msg)


# Global service instance
whatsapp_service = WhatsAppService()
