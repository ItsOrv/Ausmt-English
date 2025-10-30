import os
import pandas as pd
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

class ExcelHandler:
    def __init__(self):
        """Initialize Excel handler with path from environment variables."""
        self.excel_path = os.getenv('EXCEL_PATH', 'data/students.xlsx')
        self._validate_excel_file()
    
    def _validate_excel_file(self):
        """Validate that the Excel file exists, if not create a sample one."""
        if not os.path.exists(self.excel_path):
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(self.excel_path), exist_ok=True)
            
            # Create sample Excel file
