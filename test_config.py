#!/usr/bin/env python3
from utils.config import Config
from utils.excel_handler import ExcelHandler

print("Excel path:", Config.EXCEL_PATH)
print("Column mappings:")
print(f"  Email: {Config.EMAIL_COLUMN}")
print(f"  First Name: {Config.FIRST_NAME_COLUMN}")
print(f"  Last Name: {Config.LAST_NAME_COLUMN}")
