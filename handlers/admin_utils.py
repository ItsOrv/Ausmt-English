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
