from telethon import events, Button
from handlers.admin_utils import admin_state, db, logger, admin_required, edit_or_respond, clear_admin_state
from utils.keyboards import KeyboardManager

async def manage_courses_handler(event):
    """Handle manage courses request."""
    if not await admin_required(event):
        return
    
    logger.info(f"Admin {event.sender_id} accessing course management")
    
    # Get all courses from database
    courses = db.get_all_courses()
    
    admin_message = "📚 مدیریت دوره‌ها\n\n"
    if courses:
        for course in courses:
