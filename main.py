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
