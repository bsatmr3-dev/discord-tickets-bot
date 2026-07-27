"""
مدققات البيانات | Data Validators
"""

import re
from typing import Optional, Tuple


def validate_color(color: str) -> Tuple[bool, Optional[int]]:
    """
    تحقق من صحة اللون | Validate color hex
    
    Args:
        color: رمز اللون | Color hex code (e.g., "#FF5733")
        
    Returns:
        Tuple[bool, Optional[int]]: Valid status and color integer
    """
    if not isinstance(color, str):
        return False, None
    
    # Remove # if present
    color = color.lstrip("#")
    
    # Check if valid hex
    if not re.match(r"^[0-9A-Fa-f]{6}$", color):
        return False, None
    
    return True, int(color, 16)


def validate_emoji(emoji: str) -> bool:
    """
    تحقق من صحة الإيموجي | Validate emoji
    
    Args:
        emoji: الإيموجي | Emoji
        
    Returns:
        bool: Valid status
    """
    if not isinstance(emoji, str):
        return False
    
    # Check if emoji (simple check)
    return len(emoji) >= 1 and ord(emoji[0]) > 127


def validate_url(url: str) -> bool:
    """
    تحقق من صحة الرابط | Validate URL
    
    Args:
        url: الرابط | URL
        
    Returns:
        bool: Valid status
    """
    url_pattern = re.compile(
        r"^https?://"
        r"(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|localhost|\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"
        r"(?::\d+)?"
        r"(?:/?|[/?]\S+)$",
        re.IGNORECASE,
    )
    return url_pattern.match(url) is not None


def validate_channel_name(name: str) -> Tuple[bool, Optional[str]]:
    """
    تحقق من صحة اسم القناة | Validate channel name
    
    Args:
        name: اسم القناة | Channel name
        
    Returns:
        Tuple[bool, Optional[str]]: Valid status and cleaned name
    """
    if not isinstance(name, str):
        return False, None
    
    # Remove invalid characters
    cleaned = re.sub(r"[^a-z0-9-_]", "", name.lower())
    
    # Check length
    if len(cleaned) < 1 or len(cleaned) > 100:
        return False, None
    
    return True, cleaned
