from telethon import Button
import logging

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class KeyboardManager:
    """
    Class to manage keyboard creation for the Telegram bot.
    All keyboard buttons are defined here for easy management and consistency.
    """
