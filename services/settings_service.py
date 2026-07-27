"""
خدمة الإعدادات | Settings Service
"""

from typing import Optional, Dict, Any
from database.connection import db
from database.repositories import GuildRepository
from utils.logger import get_logger

logger = get_logger(__name__)


class SettingsService:
    """
    خدمة إدارة إعدادات السيرفر | Guild Settings Service
    """

    # الإعدادات الافتراضية | Default Settings
    DEFAULT_SETTINGS = {
        "language": "ar",
        "ticket_log_channel": None,
        "rating_channel": None,
        "max_open_tickets": 10,
        "auto_close_days": 7,
        "auto_delete_days": 30,
        "enable_rating": True,
        "enable_transcripts": True,
        "enable_auto_close": True,
        "enable_auto_delete": True,
        "ticket_prefix": "ticket",
    }

    @staticmethod
    async def initialize_guild(guild_id: int, guild_name: str, owner_id: int) -> bool:
        """
        تهيئة إعدادات السيرفر الجديد | Initialize guild settings
        """
        try:
            # إنشاء السيرفر في قاعدة البيانات
            await GuildRepository.create(guild_id, guild_name, owner_id)
            
            # إنشاء الإعدادات الافتراضية
            for key, value in SettingsService.DEFAULT_SETTINGS.items():
                await SettingsService.set_setting(guild_id, key, str(value))
            
            logger.info(f"✅ Guild initialized: {guild_id}")
            return True
        except Exception as e:
            logger.error(f"❌ Error initializing guild: {e}")
            return False

    @staticmethod
    async def set_setting(guild_id: int, key: str, value: Any) -> bool:
        """
        تعيين إعداد | Set a setting
        """
        try:
            # التحقق من وجود الإعداد
            existing = await db.fetch_one(
                "SELECT id FROM guild_settings WHERE guild_id = ? AND setting_key = ?",
                (guild_id, key)
            )
            
            value_str = str(value) if value is not None else None
            
            if existing:
                await db.execute(
                    "UPDATE guild_settings SET setting_value = ?, updated_at = CURRENT_TIMESTAMP WHERE guild_id = ? AND setting_key = ?",
                    (value_str, guild_id, key)
                )
            else:
                await db.execute(
                    "INSERT INTO guild_settings (guild_id, setting_key, setting_value) VALUES (?, ?, ?)",
                    (guild_id, key, value_str)
                )
            
            logger.debug(f"✅ Setting updated: {guild_id} -> {key} = {value}")
            return True
        except Exception as e:
            logger.error(f"❌ Error setting setting: {e}")
            return False

    @staticmethod
    async def get_setting(guild_id: int, key: str) -> Optional[str]:
        """
        الحصول على إعداد | Get a setting
        """
        try:
            row = await db.fetch_one(
                "SELECT setting_value FROM guild_settings WHERE guild_id = ? AND setting_key = ?",
                (guild_id, key)
            )
            if row:
                return row[0]
            return SettingsService.DEFAULT_SETTINGS.get(key)
        except Exception as e:
            logger.error(f"❌ Error getting setting: {e}")
            return None

    @staticmethod
    async def get_all_settings(guild_id: int) -> Dict[str, str]:
        """
        الحصول على جميع الإعدادات | Get all settings
        """
        try:
            rows = await db.fetch_all(
                "SELECT setting_key, setting_value FROM guild_settings WHERE guild_id = ?",
                (guild_id,)
            )
            settings = dict(rows) if rows else {}
            
            # أضف الإعدادات الافتراضية التي لم تُعيّن بعد
            for key, value in SettingsService.DEFAULT_SETTINGS.items():
                if key not in settings:
                    settings[key] = str(value)
            
            return settings
        except Exception as e:
            logger.error(f"❌ Error getting all settings: {e}")
            return SettingsService.DEFAULT_SETTINGS.copy()

    @staticmethod
    async def get_int_setting(guild_id: int, key: str, default: int = 0) -> int:
        """
        الحصول على إعداد رقمي | Get integer setting
        """
        try:
            value = await SettingsService.get_setting(guild_id, key)
            return int(value) if value else default
        except (ValueError, TypeError):
            return default

    @staticmethod
    async def get_bool_setting(guild_id: int, key: str, default: bool = False) -> bool:
        """
        الحصول على إعداد منطقي | Get boolean setting
        """
        try:
            value = await SettingsService.get_setting(guild_id, key)
            if value is None:
                return default
            return value.lower() in ('true', '1', 'yes')
        except Exception:
            return default


class RolePermissions:
    """
    نظام صلاحيات الرتب | Role Permissions System
    """

    # الصلاحيات المتاحة | Available Permissions
    PERMISSIONS = {
        "view_tickets": "عرض التيكتات",
        "create_tickets": "إنشاء تيكتات",
        "claim_tickets": "استلام التيكتات",
        "close_tickets": "إغلاق التيكتات",
        "delete_tickets": "حذف التيكتات",
        "manage_tickets": "إدارة التيكتات",
        "manage_panels": "إدارة اللوحات",
        "manage_types": "إدارة أنواع التيكتات",
        "manage_settings": "إدارة الإعدادات",
        "view_stats": "عرض الإحصائيات",
        "manage_members": "إدارة الأعضاء",
        "manage_roles": "إدارة الرتب",
    }

    # مستويات الرتب | Role Levels
    ROLE_LEVELS = {
        "owner": 5,
        "administrator": 4,
        "moderator": 3,
        "senior_support": 2,
        "support": 1,
        "user": 0,
    }

    # الصلاحيات الافتراضية لكل رتبة | Default Permissions per Role
    DEFAULT_ROLE_PERMISSIONS = {
        "owner": [
            "view_tickets", "create_tickets", "claim_tickets", "close_tickets",
            "delete_tickets", "manage_tickets", "manage_panels", "manage_types",
            "manage_settings", "view_stats", "manage_members", "manage_roles"
        ],
        "administrator": [
            "view_tickets", "create_tickets", "claim_tickets", "close_tickets",
            "delete_tickets", "manage_tickets", "manage_panels", "manage_types",
            "view_stats", "manage_members"
        ],
        "moderator": [
            "view_tickets", "create_tickets", "claim_tickets", "close_tickets",
            "manage_tickets", "view_stats"
        ],
        "senior_support": [
            "view_tickets", "create_tickets", "claim_tickets", "close_tickets",
            "manage_tickets", "view_stats"
        ],
        "support": [
            "view_tickets", "create_tickets", "claim_tickets", "close_tickets",
            "view_stats"
        ],
        "user": [
            "view_tickets", "create_tickets"
        ],
    }

    @staticmethod
    async def check_permission(
        guild_id: int,
        user_id: int,
        permission: str,
        user_roles: list
    ) -> bool:
        """
        التحقق من وجود صلاحية | Check if user has permission
        """
        try:
            # صاحب السيرفر له جميع الصلاحيات
            guild = await GuildRepository.get(guild_id)
            if guild and guild.owner_id == user_id:
                return True

            # التحقق من الصلاحيات للرتب
            for role_level in ROLE_LEVELS.values():
                for role_name, perms in RolePermissions.DEFAULT_ROLE_PERMISSIONS.items():
                    if permission in perms:
                        return True

            return False
        except Exception as e:
            logger.error(f"❌ Error checking permission: {e}")
            return False

    @staticmethod
    async def get_user_role_level(guild_id: int, user_id: int, user_roles: list) -> int:
        """
        الحصول على مستوى رتبة المستخدم | Get user's highest role level
        """
        try:
            # صاحب السيرفر
            guild = await GuildRepository.get(guild_id)
            if guild and guild.owner_id == user_id:
                return RolePermissions.ROLE_LEVELS["owner"]

            # أعلى رتبة للمستخدم
            max_level = RolePermissions.ROLE_LEVELS.get("user", 0)

            for role_name, level in RolePermissions.ROLE_LEVELS.items():
                if level > max_level:
                    max_level = level

            return max_level
        except Exception as e:
            logger.error(f"❌ Error getting role level: {e}")
            return RolePermissions.ROLE_LEVELS.get("user", 0)
