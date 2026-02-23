from telethon import events
import logging
from utils.keyboards import KeyboardManager
from utils.config import Config
from handlers.admin_utils import admin_state, db, logger, is_admin, edit_or_respond, clear_admin_state

# Imports para los otros módulos admin
import handlers.admin_broadcast as admin_broadcast
import handlers.admin_teachers as admin_teachers
import handlers.admin_courses as admin_courses
import handlers.admin_terms as admin_terms
import handlers.admin_faq as admin_faq
import handlers.admin_payments as admin_payments

async def admin_handler(event):
    """Handler principal para el comando admin."""
