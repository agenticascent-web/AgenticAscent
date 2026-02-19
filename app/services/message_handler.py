import logging
from app.services.database import db
from app.services.whatsapp import whatsapp_service
from data.curriculum import get_daily_topics, get_total_days

logger = logging.getLogger(__name__)


class MessageHandler:
    """Handle incoming WhatsApp messages and route them appropriately"""

    def __init__(self):
        self.db = db
        self.whatsapp = whatsapp_service

    def process_incoming_message(self, phone_number: str, message_body: str) -> bool:
        """Process incoming WhatsApp message"""
        try:
            message_lower = message_body.lower().strip()

            # Check if user exists
            user = self.db.get_user(phone_number)

            if not user:
                # New user - register them
                return self._handle_new_user(phone_number, message_lower)
            else:
                # Existing user - route to appropriate handler
                self.db.update_user_last_message(user["id"])
                self.db.log_message(
                    user["id"],
                    "incoming",
                    message_body,
                    "received"
                )
                return self._route_user_message(user, message_lower)

        except Exception as e:
            logger.error(f"Error processing message: {str(e)}")
            return False

    def _handle_new_user(self, phone_number: str, message_lower: str) -> bool:
        """Handle message from new user"""
        try:
            # Extract name if "Hi" message
            name = f"Learner {phone_number[-4:]}"

            # Create user
            user = self.db.create_user(phone_number, name)
            logger.info(f"New user registered: {phone_number}")

            # Send welcome message
            self.whatsapp.send_welcome_message(phone_number, name)
            self.db.log_message(
                user["id"],
                "outgoing",
                f"Welcome message sent to {name}",
                "sent"
            )

            return True
        except Exception as e:
            logger.error(f"Error handling new user: {str(e)}")
            return False

    def _route_user_message(self, user: dict, message_lower: str) -> bool:
        """Route message to appropriate handler based on content"""
        user_id = user["id"]
        phone_number = user["phone_number"]

        # Check message intent
        if "start" in message_lower and "learning" in message_lower:
            return self._start_learning_journey(user)
        elif "completed" in message_lower:
            return self._handle_topic_completion(user, "completed")
        elif "partial" in message_lower:
            return self._handle_topic_completion(user, "partial")
        elif "repeat" in message_lower:
            return self._handle_topic_completion(user, "repeat")
        elif "progress" in message_lower:
            return self._send_progress_report(user)
        elif "pause" in message_lower:
            return self._pause_course(user)
        elif "resume" in message_lower:
            return self._resume_course(user)
        elif "lesson" in message_lower or "topic" in message_lower:
            return self._send_todays_lesson(user)
        elif "help" in message_lower:
            return self.whatsapp.send_error_message(phone_number)
        else:
            # Unknown command
            return self.whatsapp.send_error_message(phone_number)

    def _start_learning_journey(self, user: dict) -> bool:
        """Handle start learning journey request"""
        try:
            user_id = user["id"]
            phone_number = user["phone_number"]
            current_day = user["current_day"]

            # Send today's topics
            success = self.whatsapp.send_daily_topics(phone_number, current_day)

            if success:
                # Log daily progress
                daily_topics = get_daily_topics(current_day)
                if daily_topics:
                    topic_1 = daily_topics["topics"][0]
                    topic_2 = daily_topics["topics"][1]
                    self.db.log_daily_progress(
                        user_id,
                        current_day,
                        topic_1["id"],
                        topic_2["id"]
                    )
                    logger.info(f"Learning journey started for user {user_id}")

            return success
        except Exception as e:
            logger.error(f"Error starting learning journey: {str(e)}")
            return False

    def _handle_topic_completion(self, user: dict, status: str) -> bool:
        """Handle topic completion status from user"""
        try:
            user_id = user["id"]
            phone_number = user["phone_number"]
            current_day = user["current_day"]

            if status == "completed":
                # Mark topics as completed
                daily_topics = get_daily_topics(current_day)
                if daily_topics:
                    for topic in daily_topics["topics"]:
                        self.db.log_topic_completion(user_id, topic["id"], current_day)

                # Move to next day
                next_day = current_day + 1
                total_days = get_total_days()

                if next_day > total_days:
                    # Course completed
                    self.db.update_user(user_id, {
                        "status": "completed",
                        "current_day": total_days
                    })
                    self.whatsapp.send_course_completion(phone_number)
                else:
                    # Update to next day
                    self.db.update_user(user_id, {"current_day": next_day})
                    self.whatsapp.send_progress_summary(phone_number, current_day, True)

            elif status == "partial":
                # Topics will repeat tomorrow
                self.whatsapp.send_progress_summary(phone_number, current_day, False)

            elif status == "repeat":
                # Repeat same day topics
                self.whatsapp.send_progress_summary(phone_number, current_day, False)

            self.db.log_message(
                user_id,
                "completion_status",
                f"User marked topics as {status}",
                "received"
            )
            return True

        except Exception as e:
            logger.error(f"Error handling completion: {str(e)}")
            return False

    def _send_todays_lesson(self, user: dict) -> bool:
        """Send today's lesson"""
        try:
            phone_number = user["phone_number"]
            current_day = user["current_day"]
            return self.whatsapp.send_daily_topics(phone_number, current_day)
        except Exception as e:
            logger.error(f"Error sending lesson: {str(e)}")
            return False

    def _send_progress_report(self, user: dict) -> bool:
        """Send user's progress report"""
        try:
            user_id = user["id"]
            phone_number = user["phone_number"]
            current_day = user["current_day"]
            total_days = get_total_days()
            progress_percentage = (current_day / total_days) * 100

            progress_msg = f"""
📊 *Your Learning Progress*

Current Day: {current_day}/{total_days}
Progress: {progress_percentage:.1f}% Complete

You're doing great! Keep up the momentum and continue your learning journey.

To continue with today's topics, reply with: *"Lesson"*
"""
            return self.whatsapp.send_message(phone_number, progress_msg)
        except Exception as e:
            logger.error(f"Error sending progress report: {str(e)}")
            return False

    def _pause_course(self, user: dict) -> bool:
        """Pause user's course"""
        try:
            user_id = user["id"]
            phone_number = user["phone_number"]

            self.db.update_user(user_id, {"status": "paused"})

            pause_msg = """
⏸️ *Course Paused*

Your course has been paused. You can resume anytime by replying with: *"Resume"*

We'll be here when you're ready to continue your Agentic AI learning journey!
"""
            return self.whatsapp.send_message(phone_number, pause_msg)
        except Exception as e:
            logger.error(f"Error pausing course: {str(e)}")
            return False

    def _resume_course(self, user: dict) -> bool:
        """Resume user's course"""
        try:
            user_id = user["id"]
            phone_number = user["phone_number"]

            self.db.update_user(user_id, {"status": "active"})

            resume_msg = """
▶️ *Course Resumed*

Welcome back! Your course has been resumed. 

Let's continue from where you left off. Reply with: *"Lesson"* to see today's topics!
"""
            return self.whatsapp.send_message(phone_number, resume_msg)
        except Exception as e:
            logger.error(f"Error resuming course: {str(e)}")
            return False


# Global handler instance
message_handler = MessageHandler()