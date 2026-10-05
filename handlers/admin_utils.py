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
