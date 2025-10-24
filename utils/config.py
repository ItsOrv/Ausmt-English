import os
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class Config:
    """Configuration class to manage environment variables."""
    
    # Telegram API credentials
    API_ID = os.getenv('API_ID')
    API_HASH = os.getenv('API_HASH')
    BOT_TOKEN = os.getenv('BOT_TOKEN')
    
    # Admin Telegram ID
    ADMIN_ID = int(os.getenv('ADMIN_ID', 0))
    
    # Payment information
    CARD_NUMBER = os.getenv('CARD_NUMBER', '6219-xxxx-xxxx-xxxx')
    CARD_OWNER = os.getenv('CARD_OWNER', 'نام صاحب حساب')
    
    # Excel file path
    EXCEL_PATH = os.getenv('EXCEL_PATH', 'data/students.xlsx')
    
