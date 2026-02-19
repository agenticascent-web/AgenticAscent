from fastapi import APIRouter, Request, Response
from app.services.message_handler import message_handler
from app.services.database import db
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1", tags=["whatsapp"])


@router.post("/webhook/whatsapp")
async def webhook_whatsapp(request: Request):
    """
    Webhook endpoint to receive WhatsApp messages from Twilio
    """
    try:
        # Parse form data
        form_data = await request.form()
        
        phone_number = form_data.get("From", "").replace("whatsapp:", "")
        message_body = form_data.get("Body", "")
        
        logger.info(f"Received message from {phone_number}: {message_body}")
        
        if not phone_number or not message_body:
            logger.warning("Missing phone_number or message_body")
            return Response(status_code=400)
        
        # Process the message
        success = message_handler.process_incoming_message(phone_number, message_body)
        
        if success:
            logger.info(f"Message processed successfully from {phone_number}")
            return Response(status_code=200)
        else:
            logger.error(f"Failed to process message from {phone_number}")
            return Response(status_code=500)
            
    except Exception as e:
        logger.error(f"Error in webhook: {str(e)}")
        return Response(status_code=500)


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "AgenticAscent WhatsApp Bot is running"
    }


@router.get("/users/{phone_number}")
async def get_user(phone_number: str):
    """Get user information by phone number"""
    try:
        user = db.get_user(phone_number)
        if user:
            return {
                "status": "success",
                "data": user
            }
        else:
            return {
                "status": "error",
                "message": "User not found"
            }
    except Exception as e:
        logger.error(f"Error getting user: {str(e)}")
        return {
            "status": "error",
            "message": str(e)
        }


@router.get("/users/{user_id}/progress")
async def get_user_progress(user_id: str):
    """Get user's learning progress"""
    try:
        user = db.get_user_by_id(user_id)
        if not user:
            return {
                "status": "error",
                "message": "User not found"
            }
        
        completions = db.get_user_topic_completions(user_id, user["current_day"])
        
        return {
            "status": "success",
            "data": {
                "current_day": user["current_day"],
                "status": user["status"],
                "topics_completed_today": len(completions),
                "enrolled_at": user["enrolled_at"],
                "last_message_at": user["last_message_at"]
            }
        }
    except Exception as e:
        logger.error(f"Error getting progress: {str(e)}")
        return {
            "status": "error",
            "message": str(e)
        }


@router.post("/users/{user_id}/send-followup")
async def send_manual_followup(user_id: str):
    """Manually send follow-up message to user"""
    try:
        from app.services.scheduler import scheduler_service
        
        success = scheduler_service.send_manual_followup(user_id)
        
        if success:
            return {
                "status": "success",
                "message": "Follow-up message sent"
            }
        else:
            return {
                "status": "error",
                "message": "Failed to send follow-up"
            }
    except Exception as e:
        logger.error(f"Error sending follow-up: {str(e)}")
        return {
            "status": "error",
            "message": str(e)
        }


@router.get("/stats")
async def get_stats():
    """Get statistics about the platform"""
    try:
        active_users = db.get_active_users()
        
        return {
            "status": "success",
            "data": {
                "total_active_users": len(active_users),
                "timestamp": "2024-01-01T00:00:00Z"
            }
        }
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        return {
            "status": "error",
            "message": str(e)
        }
