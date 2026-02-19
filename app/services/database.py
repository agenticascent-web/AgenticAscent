import logging
from typing import Optional, List
from datetime import datetime
import uuid
from supabase import create_client, Client
from config.settings import get_settings

logger = logging.getLogger(__name__)


class SupabaseDB:
    def __init__(self):
        settings = get_settings()
        self.client: Client = create_client(
            settings.supabase_url,
            settings.supabase_key
        )
        self.users_table = "users"
        self.topic_completion_table = "topic_completions"
        self.daily_progress_table = "daily_progress"
        self.message_logs_table = "message_logs"

    # ============ USER OPERATIONS ============

    def create_user(self, phone_number: str, name: Optional[str] = None) -> dict:
        """Create a new user"""
        try:
            user_id = str(uuid.uuid4())
            now = datetime.utcnow().isoformat()
            
            user_data = {
                "id": user_id,
                "phone_number": phone_number,
                "name": name or f"User {phone_number[-4:]}",
                "current_day": 1,
                "status": "active",
                "enrolled_at": now,
                "last_message_at": now,
                "created_at": now,
                "updated_at": now
            }
            
            response = self.client.table(self.users_table).insert(user_data).execute()
            logger.info(f"User created: {phone_number}")
            return response.data[0] if response.data else user_data
        except Exception as e:
            logger.error(f"Error creating user: {str(e)}")
            raise

    def get_user(self, phone_number: str) -> Optional[dict]:
        """Get user by phone number"""
        try:
            response = self.client.table(self.users_table).select("*").eq(
                "phone_number", phone_number
            ).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error getting user: {str(e)}")
            return None

    def get_user_by_id(self, user_id: str) -> Optional[dict]:
        """Get user by ID"""
        try:
            response = self.client.table(self.users_table).select("*").eq(
                "id", user_id
            ).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error getting user by ID: {str(e)}")
            return None

    def update_user(self, user_id: str, updates: dict) -> dict:
        """Update user information"""
        try:
            updates["updated_at"] = datetime.utcnow().isoformat()
            response = self.client.table(self.users_table).update(updates).eq(
                "id", user_id
            ).execute()
            logger.info(f"User updated: {user_id}")
            return response.data[0] if response.data else {}
        except Exception as e:
            logger.error(f"Error updating user: {str(e)}")
            raise

    def update_user_last_message(self, user_id: str):
        """Update user's last message timestamp"""
        try:
            self.update_user(user_id, {
                "last_message_at": datetime.utcnow().isoformat()
            })
        except Exception as e:
            logger.error(f"Error updating last message: {str(e)}")

    # ============ TOPIC COMPLETION OPERATIONS ============

    def log_topic_completion(self, user_id: str, topic_id: int, day: int) -> dict:
        """Log topic completion for a user"""
        try:
            completion_id = str(uuid.uuid4())
            now = datetime.utcnow().isoformat()
            
            completion_data = {
                "id": completion_id,
                "user_id": user_id,
                "topic_id": topic_id,
                "day": day,
                "completed": True,
                "completed_at": now,
                "created_at": now,
                "updated_at": now
            }
            
            response = self.client.table(self.topic_completion_table).insert(
                completion_data
            ).execute()
            logger.info(f"Topic {topic_id} marked as completed for user {user_id}")
            return response.data[0] if response.data else completion_data
        except Exception as e:
            logger.error(f"Error logging topic completion: {str(e)}")
            raise

    def get_user_topic_completions(self, user_id: str, day: int) -> list:
        """Get topic completions for a user on a specific day"""
        try:
            response = self.client.table(self.topic_completion_table).select("*").eq(
                "user_id", user_id
            ).eq("day", day).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting topic completions: {str(e)}")
            return []

    def check_day_completion(self, user_id: str, day: int) -> bool:
        """Check if user has completed both topics for a day"""
        try:
            completions = self.get_user_topic_completions(user_id, day)
            return len(completions) >= 2
        except Exception as e:
            logger.error(f"Error checking day completion: {str(e)}")
            return False

    # ============ DAILY PROGRESS OPERATIONS ============

    def log_daily_progress(self, user_id: str, day: int, topic_1_id: int, topic_2_id: int) -> dict:
        """Log daily learning progress"""
        try:
            progress_id = str(uuid.uuid4())
            now = datetime.utcnow().isoformat()
            
            progress_data = {
                "id": progress_id,
                "user_id": user_id,
                "day": day,
                "topic_1_id": topic_1_id,
                "topic_2_id": topic_2_id,
                "topic_1_completed": False,
                "topic_2_completed": False,
                "message_sent_at": now,
                "follow_up_sent_at": None,
                "user_response": None,
                "created_at": now,
                "updated_at": now
            }
            
            response = self.client.table(self.daily_progress_table).insert(
                progress_data
            ).execute()
            logger.info(f"Daily progress logged for user {user_id}, day {day}")
            return response.data[0] if response.data else progress_data
        except Exception as e:
            logger.error(f"Error logging daily progress: {str(e)}")
            raise

    def get_today_progress(self, user_id: str, day: int) -> Optional[dict]:
        """Get today's progress for a user"""
        try:
            response = self.client.table(self.daily_progress_table).select("*").eq(
                "user_id", user_id
            ).eq("day", day).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error getting today's progress: {str(e)}")
            return None

    def update_follow_up_sent(self, progress_id: str):
        """Update follow-up message sent timestamp"""
        try:
            self.client.table(self.daily_progress_table).update({
                "follow_up_sent_at": datetime.utcnow().isoformat(),
                "updated_at": datetime.utcnow().isoformat()
            }).eq("id", progress_id).execute()
            logger.info(f"Follow-up marked as sent for progress {progress_id}")
        except Exception as e:
            logger.error(f"Error updating follow-up: {str(e)}")

    def update_user_response(self, progress_id: str, response: str):
        """Update user response to follow-up message"""
        try:
            self.client.table(self.daily_progress_table).update({
                "user_response": response,
                "updated_at": datetime.utcnow().isoformat()
            }).eq("id", progress_id).execute()
            logger.info(f"User response recorded for progress {progress_id}")
        except Exception as e:
            logger.error(f"Error updating user response: {str(e)}")

    # ============ MESSAGE LOG OPERATIONS ============

    def log_message(self, user_id: str, message_type: str, message_body: str, direction: str) -> dict:
        """Log incoming or outgoing messages"""
        try:
            log_id = str(uuid.uuid4())
            now = datetime.utcnow().isoformat()
            
            log_data = {
                "id": log_id,
                "user_id": user_id,
                "message_type": message_type,
                "message_body": message_body,
                "direction": direction,
                "created_at": now
            }
            
            response = self.client.table(self.message_logs_table).insert(
                log_data
            ).execute()
            return response.data[0] if response.data else log_data
        except Exception as e:
            logger.error(f"Error logging message: {str(e)}")
            raise

    def get_user_message_logs(self, user_id: str, limit: int = 50) -> list:
        """Get message logs for a user"""
        try:
            response = self.client.table(self.message_logs_table).select("*").eq(
                "user_id", user_id
            ).order("created_at", desc=True).limit(limit).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting message logs: {str(e)}")
            return []

    # ============ HELPER OPERATIONS ============

    def get_active_users(self) -> list:
        """Get all active users"""
        try:
            response = self.client.table(self.users_table).select("*").eq(
                "status", "active"
            ).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting active users: {str(e)}")
            return []

    def get_users_needing_follow_up(self) -> list:
        """Get users who need follow-up messages today"""
        try:
            # Get all active users
            active_users = self.get_active_users()
            users_needing_followup = []
            
            for user in active_users:
                progress = self.get_today_progress(user["id"], user["current_day"])
                if progress and not progress["follow_up_sent_at"]:
                    users_needing_followup.append({
                        "user": user,
                        "progress": progress
                    })
            
            return users_needing_followup
        except Exception as e:
            logger.error(f"Error getting users needing follow-up: {str(e)}")
            return []


# Global database instance
db = SupabaseDB()