"""
مزخرفات مساعدة | Helper Decorators
"""

import asyncio
import time
from functools import wraps
from typing import Callable, Dict, Any
import discord
from utils.logger import get_logger

logger = get_logger(__name__)

# Cooldown tracking
cooldowns: Dict[int, float] = {}


def cooldown(seconds: int) -> Callable:
    """
    مزخرف Cooldown | Cooldown decorator
    
    Args:
        seconds: عدد الثواني | Number of seconds
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(ctx, *args, **kwargs):
            user_id = ctx.user.id if hasattr(ctx, "user") else ctx.author.id
            now = time.time()
            
            if user_id in cooldowns:
                if now - cooldowns[user_id] < seconds:
                    await ctx.response.send_message(
                        f"يجب عليك الانتظار {seconds - (now - cooldowns[user_id]):.0f} ثانية",
                        ephemeral=True,
                    )
                    return
            
            cooldowns[user_id] = now
            try:
                return await func(ctx, *args, **kwargs)
            except Exception as e:
                logger.error(f"Error in {func.__name__}: {e}")
                raise
        
        return wrapper
    return decorator


def require_permission(permission: str) -> Callable:
    """
    مزخرف التحقق من الصلاحيات | Permission checking decorator
    
    Args:
        permission: الصلاحية المطلوبة | Required permission
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(ctx, *args, **kwargs):
            # Check if user has permission
            # This will be implemented in the database service
            return await func(ctx, *args, **kwargs)
        
        return wrapper
    return decorator


def log_action(action_type: str) -> Callable:
    """
    مزخرف تسجيل الإجراء | Action logging decorator
    
    Args:
        action_type: نوع الإجراء | Type of action
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(ctx, *args, **kwargs):
            logger.info(f"Action: {action_type} by {ctx.user.id}")
            return await func(ctx, *args, **kwargs)
        
        return wrapper
    return decorator
