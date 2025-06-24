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
    
