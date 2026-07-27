"""
نماذج قاعدة البيانات | Database Models
"""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Guild:
    """
    نموذج السيرفر | Guild Model
    """
    id: int
    name: str
    owner_id: int
    language: str = "ar"
    prefix: str = "/"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


@dataclass
class User:
    """
    نموذج المستخدم | User Model
    """
    id: int
    username: str
    avatar_url: Optional[str] = None
    created_at: Optional[datetime] = None


@dataclass
class TicketType:
    """
    نموذج نوع التيكت | Ticket Type Model
    """
    id: int
    guild_id: int
    name: str
    description: Optional[str] = None
    emoji: Optional[str] = None
    color: int = 0x3498db
    image_url: Optional[str] = None
    thumbnail_url: Optional[str] = None
    category_id: Optional[int] = None
    channel_name_format: str = "{user}-{ticket}"
    welcome_message: Optional[str] = None
    enabled: bool = True
    position: int = 0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


@dataclass
class Panel:
    """
    نموذج لوحة التيكتات | Panel Model
    """
    id: int
    guild_id: int
    name: str
    message_id: Optional[int] = None
    channel_id: Optional[int] = None
    embed_title: Optional[str] = None
    embed_description: Optional[str] = None
    embed_color: int = 0x3498db
    embed_image_url: Optional[str] = None
    embed_thumbnail_url: Optional[str] = None
    embed_banner_url: Optional[str] = None
    embed_footer: Optional[str] = None
    embed_author: Optional[str] = None
    enabled: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


@dataclass
class Ticket:
    """
    نموذج التيكت | Ticket Model
    """
    id: int
    guild_id: int
    ticket_type_id: int
    channel_id: int
    user_id: int
    count: int
    claimed_by: Optional[int] = None
    status: str = "open"
    created_at: Optional[datetime] = None
    closed_at: Optional[datetime] = None
    reopened_at: Optional[datetime] = None


@dataclass
class Rating:
    """
    نموذج تقييم التيكت | Rating Model
    """
    id: int
    ticket_id: int
    rating: int
    comment: Optional[str] = None
    anonymous: bool = False
    created_at: Optional[datetime] = None


@dataclass
class Log:
    """
    نموذج السجل | Log Model
    """
    id: int
    guild_id: int
    action_type: str
    user_id: int
    target_id: Optional[int] = None
    target_type: Optional[str] = None
    details: Optional[str] = None
    created_at: Optional[datetime] = None


@dataclass
class Blacklist:
    """
    نموذج القائمة السوداء | Blacklist Model
    """
    id: int
    guild_id: int
    target_id: int
    target_type: str
    reason: Optional[str] = None
    duration: Optional[int] = None
    banned_by: Optional[int] = None
    created_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None


@dataclass
class Whitelist:
    """
    نموذج القائمة البيضاء | Whitelist Model
    """
    id: int
    guild_id: int
    target_id: int
    target_type: str
    added_by: int
    created_at: Optional[datetime] = None
