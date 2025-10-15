import logging
import asyncio
import os
from telethon import TelegramClient, events
from dotenv import load_dotenv

# Local imports
from database import Database
from utils.config import Config
from handlers.start import register_start_handlers
from handlers.registration import register_registration_handlers
from handlers.admin import register_admin_handlers

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Ensure data directories exist
os.makedirs('data/receipts', exist_ok=True)

async def main():
    """
    Main function to start the bot.
    """
    # Load environment variables
    load_dotenv()
    
    # Validate configuration
    if not Config.validate_config():
        logger.error("Invalid configuration. Please check your .env file.")
        return
    
