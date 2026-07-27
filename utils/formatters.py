"""
منسقات البيانات | Data Formatters
"""

from datetime import datetime, timedelta
from typing import Optional
import discord


def format_time(date: datetime) -> str:
    """
    نسق الوقت | Format time
    
    Args:
        date: التاريخ | Date
        
    Returns:
        str: منسق الوقت | Formatted time
    """
    return date.strftime("%Y-%m-%d %H:%M:%S")


def format_duration(seconds: int) -> str:
    """
    نسق المدة الزمنية | Format duration
    
    Args:
        seconds: الثواني | Seconds
        
    Returns:
        str: المدة المنسقة | Formatted duration
    """
    if seconds < 60:
        return f"{seconds}s"
    elif seconds < 3600:
        return f"{seconds // 60}m"
    elif seconds < 86400:
        return f"{seconds // 3600}h"
    else:
        return f"{seconds // 86400}d"


def format_user(user: discord.User) -> str:
    """
    نسق اسم المستخدم | Format user
    
    Args:
        user: المستخدم | User
        
    Returns:
        str: اسم المستخدم المنسق | Formatted username
    """
    return f"{user.mention} ({user.id})"


def format_channel(channel: discord.TextChannel) -> str:
    """
    نسق اسم القناة | Format channel
    
    Args:
        channel: القناة | Channel
        
    Returns:
        str: اسم القناة المنسق | Formatted channel
    """
    return f"{channel.mention} ({channel.id})"


def format_role(role: discord.Role) -> str:
    """
    نسق اسم الرتبة | Format role
    
    Args:
        role: الرتبة | Role
        
    Returns:
        str: اسم الرتبة المنسق | Formatted role
    """
    return f"{role.mention} ({role.id})"
