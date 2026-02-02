"""
This file serves as an entry point for the admin functionality.
The admin functionality has been modularized into separate files:
- admin_core.py - Core admin functionality
- admin_utils.py - Utility functions for admin
- admin_broadcast.py - Broadcasting functionality
- admin_teachers.py - Teacher management
- admin_courses.py - Course management
- admin_terms.py - Term management
- admin_faq.py - FAQ management
- admin_payments.py - Payment management
"""

from handlers.admin_core import (
    admin_handler,
    back_to_admin_menu_handler,
    cancel_admin_handler,
    register_admin_handlers
)

# Re-export key components for backwards compatibility
__all__ = [
    'admin_handler', 
    'back_to_admin_menu_handler',
    'cancel_admin_handler',
    'register_admin_handlers'
]

# The main registration function register_admin_handlers in admin_core.py
# will register all handlers from the modular admin components.                                  buttons=KeyboardManager.back_to_main())
    
    @bot.on(events.CallbackQuery(pattern=r'cancel_broadcast'))
    async def cancel_broadcast_handler(event):
        """Handler for cancelling broadcast message."""
        sender = await event.get_sender()
        sender_id = sender.id
        
        # Check if sender is admin
        if sender_id != Config.ADMIN_ID:
            await event.answer("شما مجوز انجام این عملیات را ندارید.", alert=True)
            return
        
        # Clear admin state
        admin_state.pop(sender_id, None)
        
        await event.edit("ارسال پیام گروهی لغو شد.", buttons=KeyboardManager.back_to_main())
    
    @bot.on(events.NewMessage(pattern='/cancel'))
    async def cancel_admin_handler(event):
        """Handler for admin cancelling operations."""
        sender = await event.get_sender()
        sender_id = sender.id
        
        # Check if sender is admin
        if sender_id != Config.ADMIN_ID:
            return
        
        # Clear admin state
        admin_state.pop(sender_id, None)
        
        await event.respond("عملیات لغو شد.", buttons=KeyboardManager.back_to_main())
    
    logger.info("Admin handlers registered successfully") 