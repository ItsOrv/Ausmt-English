from telethon import events, Button
from handlers.admin_utils import admin_state, db, logger, admin_required, edit_or_respond, clear_admin_state
from utils.keyboards import KeyboardManager

async def manage_terms_handler(event):
    """Handle manage terms request."""
    if not await admin_required(event):
        return
    
    logger.info(f"Admin {event.sender_id} accessing term management")
    
