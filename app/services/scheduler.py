import logging
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime
import pytz
from app.services.database import db
from app.services.whatsapp import whatsapp_service
from data.curriculum import get_daily_topics

logger = logging.getLogger(__name__)


class SchedulerService:
    """Handle scheduled tasks like daily lessons and follow-ups"""

    def __init__(self):
        self.scheduler = BackgroundScheduler()
        self.db = db
        self.whatsapp = whatsapp_service
        self.timezone = pytz.timezone('UTC')

    def start(self):
        """Start the scheduler"""
        try:
            # Schedule morning lesson at 9 AM UTC
            self.scheduler.add_job(
                self.send_daily_lessons,
                CronTrigger(hour=9, minute=0, timezone=self.timezone),
                id='daily_lessons',
                name='Send daily lessons at 9 AM'
            )

            # Schedule evening follow-up at 6 PM UTC
            self.scheduler.add_job(
                self.send_evening_followup,
                CronTrigger(hour=18, minute=0, timezone=self.timezone),
                id='evening_followup',
                name='Send evening follow-up at 6 PM'
            )

            self.scheduler.start()
            logger.info("Scheduler started successfully")
        except Exception as e:
            logger.error(f"Error starting scheduler: {str(e)}")
            raise

    def stop(self):
        """Stop the scheduler"""
        try:
            if self.scheduler.running:
                self.scheduler.shutdown()
                logger.info("Scheduler stopped")
        except Exception as e:
            logger.error(f"Error stopping scheduler: {str(e)}")

    def send_daily_lessons(self):
        """Send daily lessons to all active users"""
        try:
            active_users = self.db.get_active_users()
            logger.info(f"Sending daily lessons to {len(active_users)} active users")

            for user in active_users:
                try:
                    user_id = user["id"]
                    phone_number = user["phone_number"]
                    current_day = user["current_day"]

                    # Send daily topics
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
                            logger.info(f"Daily lesson sent to user {user_id}")
                    else:
                        logger.warning(f"Failed to send lesson to user {user_id}")

                except Exception as e:
                    logger.error(f"Error sending lesson to user: {str(e)}")
                    continue

        except Exception as e:
            logger.error(f"Error in send_daily_lessons: {str(e)}")

    def send_evening_followup(self):
        """Send evening follow-up messages to check completion status"""
        try:
            active_users = self.db.get_active_users()
            logger.info(f"Sending evening follow-ups to {len(active_users)} active users")

            for user in active_users:
                try:
                    user_id = user["id"]
                    phone_number = user["phone_number"]
                    current_day = user["current_day"]

                    # Check if follow-up already sent today
                    progress = self.db.get_today_progress(user_id, current_day)

                    if progress and not progress["follow_up_sent_at"]:
                        # Send follow-up
                        success = self.whatsapp.send_follow_up_message(phone_number, current_day)

                        if success:
                            self.db.update_follow_up_sent(progress["id"])
                            logger.info(f"Evening follow-up sent to user {user_id}")
                        else:
                            logger.warning(f"Failed to send follow-up to user {user_id}")
                    else:
                        logger.debug(f"Follow-up already sent to user {user_id} or no progress recorded")

                except Exception as e:
                    logger.error(f"Error sending follow-up to user: {str(e)}")
                    continue

        except Exception as e:
            logger.error(f"Error in send_evening_followup: {str(e)}")

    def send_manual_followup(self, user_id: str) -> bool:
        """Manually send follow-up to a specific user"""
        try:
            user = self.db.get_user_by_id(user_id)
            if not user:
                logger.error(f"User {user_id} not found")
                return False

            phone_number = user["phone_number"]
            current_day = user["current_day"]

            return self.whatsapp.send_follow_up_message(phone_number, current_day)
        except Exception as e:
            logger.error(f"Error sending manual follow-up: {str(e)}")
            return False


# Global scheduler instance
scheduler_service = SchedulerService()
