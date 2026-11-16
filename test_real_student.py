#!/usr/bin/env python3
from utils.excel_handler import ExcelHandler

handler = ExcelHandler()

# Try looking up a real student email from the data file
student_emails = [
    "worldn12@gmail.com",  # First email in the file
    "mahakazizi27@gmail.com",  # Second email
    "elaheesmailikh2024@gmail.com"  # Third email
]

print("Testing student lookup by email:")
