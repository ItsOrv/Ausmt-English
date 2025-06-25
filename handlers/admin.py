from telethon import events
import logging
from utils.keyboards import KeyboardManager
from database import Database
from utils.config import Config

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create database instance
db = Database()

# Admin state storage
admin_state = {}

async def register_admin_handlers(bot):
    """Register all admin handlers."""
    
    @bot.on(events.NewMessage(pattern='/admin'))
    async def admin_handler(event):
        """Handler for admin command."""
        sender = await event.get_sender()
        sender_id = sender.id
        
        # Check if sender is admin
        if sender_id != Config.ADMIN_ID:
            await event.respond("شما مجوز دسترسی به پنل ادمین را ندارید.")
            return
