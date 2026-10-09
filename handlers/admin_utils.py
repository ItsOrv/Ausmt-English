"""
Utility functions for admin handlers.
"""
from telethon import events
import logging
from utils.keyboards import KeyboardManager
from utils.config import Config
from database import Database

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create database instance
db = Database()

# Dictionary to store admin state
admin_state = {}

async def is_admin(event):
    """Check if the sender is an admin."""
    sender = await event.get_sender()
    return str(sender.id) == str(Config.ADMIN_ID)

async def admin_required(event):
    """Check if sender is admin, send error if not."""
    if not await is_admin(event):
        await event.answer("⛔ شما دسترسی به این بخش را ندارید.", alert=True)
        return False
    return True

async def edit_or_respond(event, text, buttons=None):
    """Edit the message if possible, otherwise respond with a new message."""
    try:
        await event.edit(text, buttons=buttons)
    except Exception as e:
