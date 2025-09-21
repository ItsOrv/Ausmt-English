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

async def register_start_handlers(bot):
    """Register all start and main menu handlers."""
    
    @bot.on(events.NewMessage(pattern='/start'))
    async def start_handler(event):
        """Handler for /start command."""
        sender = await event.get_sender()
        logger.info(f"Start command received from {sender.id}")
        
        # Welcome message with user's first name
        welcome_message = f"""سلام {sender.first_name}! 👋

