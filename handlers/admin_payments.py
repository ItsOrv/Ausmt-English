from telethon import events
from handlers.admin_utils import admin_state, db, logger, admin_required, edit_or_respond
from utils.keyboards import KeyboardManager

async def manage_payments_handler(event):
    """Handler for managing payments."""
    if not await admin_required(event):
        return
    
    sender_id = (await event.get_sender()).id
    
    # Get pending registrations
    try:
        pending_registrations = db.get_pending_registrations()
        logger.info(f"Found {len(pending_registrations) if pending_registrations else 0} pending registrations")
