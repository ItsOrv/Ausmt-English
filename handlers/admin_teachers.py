from telethon import events, Button
from handlers.admin_utils import admin_state, db, logger, admin_required, edit_or_respond, clear_admin_state
from utils.keyboards import KeyboardManager

async def manage_teachers_handler(event):
    """Handle manage teachers request."""
    if not await admin_required(event):
        return
    
    logger.info(f"Admin {event.sender_id} accessing teacher management")
    
    # Get all teachers from database
    teachers = db.get_all_teachers()
    
    admin_message = "👨‍🏫 مدیریت اساتید\n\n"
    if teachers:
        for teacher in teachers:
            teacher_id, name, term_id, bio = teacher
            admin_message += f"🔹 شناسه: {teacher_id}\n"
            admin_message += f"🔹 نام: {name}\n"
            admin_message += f"🔹 شناسه ترم: {term_id}\n"
            admin_message += f"🔹 بیوگرافی: {bio[:50]}...\n\n"
