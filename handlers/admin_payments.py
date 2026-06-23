from telethon import events
from handlers.admin_utils import admin_state, db, logger, admin_required, edit_or_respond
from utils.keyboards import KeyboardManager

async def manage_payments_handler(event):
    """Handler for managing payments."""
