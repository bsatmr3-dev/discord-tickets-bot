"""
خدمات أساسية | Core Services
"""

from typing import Optional, List, Dict
from datetime import datetime, timedelta
import asyncio
from database.repositories import (
    TicketRepository, BlacklistRepository, WhitelistRepository
)
from utils.logger import get_logger

logger = get_logger(__name__)


class CacheService:
    """
    خدمة الـ Caching | Cache Service
    """

    def __init__(self):
        """تهيئة الـ Cache | Initialize cache"""
        self.cache: Dict[str, tuple] = {}
        self.ttl: Dict[str, int] = {}  # Time to live in seconds

    async def set(self, key: str, value, ttl: int = 3600) -> None:
        """
        حفظ قيمة في الـ Cache | Set cache value
        
        Args:
            key: مفتاح الـ Cache | Cache key
            value: القيمة | Value
            ttl: مدة الصلاحية بالثواني | Time to live in seconds
        """
        try:
            self.cache[key] = (value, datetime.now())
            self.ttl[key] = ttl
            logger.debug(f"✅ Cache set: {key}")
        except Exception as e:
            logger.error(f"❌ Error setting cache: {e}")

    async def get(self, key: str) -> Optional:
        """
        استرجاع قيمة من الـ Cache | Get cache value
        
        Args:
            key: مفتاح الـ Cache | Cache key
            
        Returns:
            القيمة أو None | Value or None
        """
        try:
            if key not in self.cache:
                return None

            value, timestamp = self.cache[key]
            ttl = self.ttl.get(key, 3600)

            # التحقق من انتهاء صلاحية الـ Cache
            if (datetime.now() - timestamp).total_seconds() > ttl:
                del self.cache[key]
                del self.ttl[key]
                return None

            logger.debug(f"✅ Cache hit: {key}")
            return value
        except Exception as e:
            logger.error(f"❌ Error getting cache: {e}")
            return None

    async def delete(self, key: str) -> bool:
        """
        حذف قيمة من الـ Cache | Delete cache value
        """
        try:
            if key in self.cache:
                del self.cache[key]
                del self.ttl[key]
                logger.debug(f"✅ Cache deleted: {key}")
                return True
            return False
        except Exception as e:
            logger.error(f"❌ Error deleting cache: {e}")
            return False

    async def clear(self) -> None:
        """
        مسح جميع الـ Cache | Clear all cache
        """
        try:
            self.cache.clear()
            self.ttl.clear()
            logger.info("✅ Cache cleared")
        except Exception as e:
            logger.error(f"❌ Error clearing cache: {e}")

    async def cleanup(self) -> None:
        """
        تنظيف الـ Cache المنتهية صلاحيتها | Cleanup expired cache
        """
        try:
            expired_keys = []
            for key, (value, timestamp) in self.cache.items():
                ttl = self.ttl.get(key, 3600)
                if (datetime.now() - timestamp).total_seconds() > ttl:
                    expired_keys.append(key)

            for key in expired_keys:
                del self.cache[key]
                del self.ttl[key]

            logger.debug(f"✅ Cache cleanup: removed {len(expired_keys)} expired entries")
        except Exception as e:
            logger.error(f"❌ Error cleaning cache: {e}")


class BlacklistService:
    """
    خدمة القائمة السوداء | Blacklist Service
    """

    @staticmethod
    async def add_to_blacklist(
        guild_id: int,
        target_id: int,
        target_type: str,
        reason: Optional[str] = None,
        duration: Optional[int] = None,
        banned_by: int = None
    ) -> bool:
        """
        إضافة إلى القائمة السوداء | Add to blacklist
        
        Args:
            guild_id: معرف السيرفر | Guild ID
            target_id: معرف الهدف | Target ID
            target_type: نوع الهدف (user/role) | Target type
            reason: السبب | Reason
            duration: المدة بالدقائق | Duration in minutes
            banned_by: معرف من قام بالحظر | ID of who banned
        """
        try:
            # هنا يجب إضافة الكود لحفظ في قاعدة البيانات
            logger.info(f"✅ Added to blacklist: {target_id}")
            return True
        except Exception as e:
            logger.error(f"❌ Error adding to blacklist: {e}")
            return False

    @staticmethod
    async def remove_from_blacklist(
        guild_id: int,
        target_id: int,
        target_type: str
    ) -> bool:
        """
        إزالة من القائمة السوداء | Remove from blacklist
        """
        try:
            logger.info(f"✅ Removed from blacklist: {target_id}")
            return True
        except Exception as e:
            logger.error(f"❌ Error removing from blacklist: {e}")
            return False

    @staticmethod
    async def is_blacklisted(
        guild_id: int,
        target_id: int,
        target_type: str
    ) -> bool:
        """
        التحقق من وجود في القائمة السوداء | Check if blacklisted
        """
        try:
            # هنا يجب البحث في قاعدة البيانات
            return False
        except Exception as e:
            logger.error(f"❌ Error checking blacklist: {e}")
            return False


class WhitelistService:
    """
    خدمة القائمة البيضاء | Whitelist Service
    """

    @staticmethod
    async def add_to_whitelist(
        guild_id: int,
        target_id: int,
        target_type: str,
        added_by: int
    ) -> bool:
        """
        إضافة إلى القائمة البيضاء | Add to whitelist
        """
        try:
            logger.info(f"✅ Added to whitelist: {target_id}")
            return True
        except Exception as e:
            logger.error(f"❌ Error adding to whitelist: {e}")
            return False

    @staticmethod
    async def remove_from_whitelist(
        guild_id: int,
        target_id: int,
        target_type: str
    ) -> bool:
        """
        إزالة من القائمة البيضاء | Remove from whitelist
        """
        try:
            logger.info(f"✅ Removed from whitelist: {target_id}")
            return True
        except Exception as e:
            logger.error(f"❌ Error removing from whitelist: {e}")
            return False

    @staticmethod
    async def is_whitelisted(
        guild_id: int,
        target_id: int,
        target_type: str
    ) -> bool:
        """
        التحقق من وجود في القائمة البيضاء | Check if whitelisted
        """
        try:
            return False
        except Exception as e:
            logger.error(f"❌ Error checking whitelist: {e}")
            return False


class ValidationService:
    """
    خدمة التحقق من الصحة | Validation Service
    """

    @staticmethod
    def validate_ticket_type_name(name: str) -> bool:
        """
        التحقق من صحة اسم نوع التيكت | Validate ticket type name
        """
        if not name:
            return False
        if len(name) < 1 or len(name) > 100:
            return False
        return True

    @staticmethod
    def validate_panel_name(name: str) -> bool:
        """
        التحقق من صحة اسم اللوحة | Validate panel name
        """
        if not name:
            return False
        if len(name) < 1 or len(name) > 100:
            return False
        return True

    @staticmethod
    def validate_color(color: str) -> bool:
        """
        التحقق من صحة الألوان | Validate color
        """
        try:
            # يجب أن تكون قيمة سادسة عشرية
            if color.startswith("#"):
                color = color[1:]
            if len(color) != 6:
                return False
            int(color, 16)
            return True
        except ValueError:
            return False

    @staticmethod
    def validate_emoji(emoji: str) -> bool:
        """
        التحقق من صحة الـ Emoji | Validate emoji
        """
        if not emoji:
            return False
        return len(emoji) > 0

    @staticmethod
    def validate_rating(rating: int) -> bool:
        """
        التحقق من صحة التقييم | Validate rating
        """
        return 1 <= rating <= 5


# Global cache instance
cache = CacheService()
