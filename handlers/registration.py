from telethon import events
import logging
import re
import os
from datetime import datetime
from utils.keyboards import KeyboardManager
from database import Database
from utils.config import Config
from utils.excel_handler import ExcelHandler

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create database and Excel handler instances
db = Database()
excel_handler = ExcelHandler()

# Dictionary to store user states and data
user_data = {}

