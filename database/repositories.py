"""
مستودعات البيانات | Data Repositories
"""

from typing import Optional, List
from datetime import datetime
from database.connection import db
from database.models import (
    Guild, User, Ticket, TicketType, Panel, Rating, Log, Blacklist, Whitelist
)
from utils.logger import get_logger

logger = get_logger(__name__)


class GuildRepository:
    """
    مستودع السيرفرات | Guild Repository
    """

    @staticmethod
    async def create(guild_id: int, name: str, owner_id: int) -> bool:
        """
        إنشاء سيرفر جديد | Create new guild
        """
        try:
            await db.execute(
                """
                INSERT INTO guilds (id, name, owner_id)
                VALUES (?, ?, ?)
                """,
                (guild_id, name, owner_id)
            )
            logger.info(f"✅ Guild created: {guild_id}")
            return True
        except Exception as e:
            logger.error(f"❌ Error creating guild: {e}")
            return False

    @staticmethod
    async def get(guild_id: int) -> Optional[Guild]:
        """
        جلب سيرفر | Get guild
        """
        try:
            row = await db.fetch_one(
                "SELECT * FROM guilds WHERE id = ?",
                (guild_id,)
            )
            if row:
                return Guild(*row)
            return None
        except Exception as e:
            logger.error(f"❌ Error getting guild: {e}")
            return None

    @staticmethod
    async def update_language(guild_id: int, language: str) -> bool:
        """
        تحديث لغة السيرفر | Update guild language
        """
        try:
            await db.execute(
                "UPDATE guilds SET language = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                (language, guild_id)
            )
            return True
        except Exception as e:
            logger.error(f"❌ Error updating guild language: {e}")
            return False


class UserRepository:
    """
    مستودع المستخدمين | User Repository
    """

    @staticmethod
    async def create_or_update(user_id: int, username: str, avatar_url: Optional[str] = None) -> bool:
        """
        إنشاء أو تحديث مستخدم | Create or update user
        """
        try:
            existing = await db.fetch_one(
                "SELECT id FROM users WHERE id = ?",
                (user_id,)
            )
            
            if existing:
                await db.execute(
                    "UPDATE users SET username = ?, avatar_url = ? WHERE id = ?",
                    (username, avatar_url, user_id)
                )
            else:
                await db.execute(
                    "INSERT INTO users (id, username, avatar_url) VALUES (?, ?, ?)",
                    (user_id, username, avatar_url)
                )
            return True
        except Exception as e:
            logger.error(f"❌ Error creating/updating user: {e}")
            return False

    @staticmethod
    async def get(user_id: int) -> Optional[User]:
        """
        جلب مستخدم | Get user
        """
        try:
            row = await db.fetch_one(
                "SELECT * FROM users WHERE id = ?",
                (user_id,)
            )
            if row:
                return User(*row)
            return None
        except Exception as e:
            logger.error(f"❌ Error getting user: {e}")
            return None


class TicketRepository:
    """
    مستودع التيكتات | Ticket Repository
    """

    @staticmethod
    async def create(
        guild_id: int,
        ticket_type_id: int,
        channel_id: int,
        user_id: int,
        count: int
    ) -> Optional[int]:
        """
        إنشاء تيكت جديد | Create new ticket
        """
        try:
            cursor = await db.db.execute(
                """
                INSERT INTO tickets (guild_id, ticket_type_id, channel_id, user_id, count)
                VALUES (?, ?, ?, ?, ?)
                """,
                (guild_id, ticket_type_id, channel_id, user_id, count)
            )
            await db.db.commit()
            logger.info(f"✅ Ticket created: {cursor.lastrowid}")
            return cursor.lastrowid
        except Exception as e:
            logger.error(f"❌ Error creating ticket: {e}")
            return None

    @staticmethod
    async def get(ticket_id: int) -> Optional[Ticket]:
        """
        جلب تيكت | Get ticket
        """
        try:
            row = await db.fetch_one(
                "SELECT * FROM tickets WHERE id = ?",
                (ticket_id,)
            )
            if row:
                return Ticket(*row)
            return None
        except Exception as e:
            logger.error(f"❌ Error getting ticket: {e}")
            return None

    @staticmethod
    async def get_by_channel(channel_id: int) -> Optional[Ticket]:
        """
        جلب تيكت من رقم القناة | Get ticket by channel ID
        """
        try:
            row = await db.fetch_one(
                "SELECT * FROM tickets WHERE channel_id = ?",
                (channel_id,)
            )
            if row:
                return Ticket(*row)
            return None
        except Exception as e:
            logger.error(f"❌ Error getting ticket by channel: {e}")
            return None

    @staticmethod
    async def update_status(ticket_id: int, status: str) -> bool:
        """
        تحديث حالة التيكت | Update ticket status
        """
        try:
            closed_at = datetime.now() if status == "closed" else None
            await db.execute(
                "UPDATE tickets SET status = ?, closed_at = ? WHERE id = ?",
                (status, closed_at, ticket_id)
            )
            return True
        except Exception as e:
            logger.error(f"❌ Error updating ticket status: {e}")
            return False

    @staticmethod
    async def claim(ticket_id: int, user_id: int) -> bool:
        """
        استلام تيكت | Claim ticket
        """
        try:
            await db.execute(
                "UPDATE tickets SET claimed_by = ? WHERE id = ?",
                (user_id, ticket_id)
            )
            return True
        except Exception as e:
            logger.error(f"❌ Error claiming ticket: {e}")
            return False

    @staticmethod
    async def unclaim(ticket_id: int) -> bool:
        """
        إلغاء استلام تيكت | Unclaim ticket
        """
        try:
            await db.execute(
                "UPDATE tickets SET claimed_by = NULL WHERE id = ?",
                (ticket_id,)
            )
            return True
        except Exception as e:
            logger.error(f"❌ Error unclaiming ticket: {e}")
            return False

    @staticmethod
    async def get_guild_tickets(guild_id: int, status: Optional[str] = None) -> List[Ticket]:
        """
        جلب تيكتات السيرفر | Get guild tickets
        """
        try:
            if status:
                rows = await db.fetch_all(
                    "SELECT * FROM tickets WHERE guild_id = ? AND status = ? ORDER BY created_at DESC",
                    (guild_id, status)
                )
            else:
                rows = await db.fetch_all(
                    "SELECT * FROM tickets WHERE guild_id = ? ORDER BY created_at DESC",
                    (guild_id,)
                )
            return [Ticket(*row) for row in rows]
        except Exception as e:
            logger.error(f"❌ Error getting guild tickets: {e}")
            return []

    @staticmethod
    async def count_by_status(guild_id: int, status: str) -> int:
        """
        عد التيكتات حسب الحالة | Count tickets by status
        """
        try:
            row = await db.fetch_one(
                "SELECT COUNT(*) FROM tickets WHERE guild_id = ? AND status = ?",
                (guild_id, status)
            )
            return row[0] if row else 0
        except Exception as e:
            logger.error(f"❌ Error counting tickets: {e}")
            return 0


class TicketTypeRepository:
    """
    مستودع أنواع التيكتات | Ticket Type Repository
    """

    @staticmethod
    async def create(
        guild_id: int,
        name: str,
        description: Optional[str] = None,
        emoji: Optional[str] = None,
        color: int = 0x3498db
    ) -> Optional[int]:
        """
        إنشاء نوع تيكت جديد | Create new ticket type
        """
        try:
            cursor = await db.db.execute(
                """
                INSERT INTO ticket_types (guild_id, name, description, emoji, color)
                VALUES (?, ?, ?, ?, ?)
                """,
                (guild_id, name, description, emoji, color)
            )
            await db.db.commit()
            logger.info(f"✅ Ticket type created: {cursor.lastrowid}")
            return cursor.lastrowid
        except Exception as e:
            logger.error(f"❌ Error creating ticket type: {e}")
            return None

    @staticmethod
    async def get(ticket_type_id: int) -> Optional[TicketType]:
        """
        جلب نوع تيكت | Get ticket type
        """
        try:
            row = await db.fetch_one(
                "SELECT * FROM ticket_types WHERE id = ?",
                (ticket_type_id,)
            )
            if row:
                return TicketType(*row)
            return None
        except Exception as e:
            logger.error(f"❌ Error getting ticket type: {e}")
            return None

    @staticmethod
    async def get_guild_types(guild_id: int) -> List[TicketType]:
        """
        جلب أنواع التيكتات الخاصة بالسيرفر | Get guild ticket types
        """
        try:
            rows = await db.fetch_all(
                "SELECT * FROM ticket_types WHERE guild_id = ? AND enabled = 1 ORDER BY position",
                (guild_id,)
            )
            return [TicketType(*row) for row in rows]
        except Exception as e:
            logger.error(f"❌ Error getting guild types: {e}")
            return []

    @staticmethod
    async def update(ticket_type_id: int, **kwargs) -> bool:
        """
        تحديث نوع التيكت | Update ticket type
        """
        try:
            allowed_fields = {
                'name', 'description', 'emoji', 'color', 'image_url',
                'thumbnail_url', 'category_id', 'channel_name_format',
                'welcome_message', 'enabled', 'position'
            }
            
            fields = {k: v for k, v in kwargs.items() if k in allowed_fields}
            if not fields:
                return False
            
            set_clause = ', '.join([f"{k} = ?" for k in fields.keys()])
            values = list(fields.values()) + [ticket_type_id]
            
            await db.execute(
                f"UPDATE ticket_types SET {set_clause} WHERE id = ?",
                tuple(values)
            )
            return True
        except Exception as e:
            logger.error(f"❌ Error updating ticket type: {e}")
            return False

    @staticmethod
    async def delete(ticket_type_id: int) -> bool:
        """
        حذف نوع التيكت | Delete ticket type
        """
        try:
            await db.execute(
                "DELETE FROM ticket_types WHERE id = ?",
                (ticket_type_id,)
            )
            logger.info(f"✅ Ticket type deleted: {ticket_type_id}")
            return True
        except Exception as e:
            logger.error(f"❌ Error deleting ticket type: {e}")
            return False


class PanelRepository:
    """
    مستودع اللوحات | Panel Repository
    """

    @staticmethod
    async def create(
        guild_id: int,
        name: str,
        embed_title: Optional[str] = None,
        embed_description: Optional[str] = None
    ) -> Optional[int]:
        """
        إنشاء لوحة جديدة | Create new panel
        """
        try:
            cursor = await db.db.execute(
                """
                INSERT INTO panels (guild_id, name, embed_title, embed_description)
                VALUES (?, ?, ?, ?)
                """,
                (guild_id, name, embed_title, embed_description)
            )
            await db.db.commit()
            logger.info(f"✅ Panel created: {cursor.lastrowid}")
            return cursor.lastrowid
        except Exception as e:
            logger.error(f"❌ Error creating panel: {e}")
            return None

    @staticmethod
    async def get(panel_id: int) -> Optional[Panel]:
        """
        جلب لوحة | Get panel
        """
        try:
            row = await db.fetch_one(
                "SELECT * FROM panels WHERE id = ?",
                (panel_id,)
            )
            if row:
                return Panel(*row)
            return None
        except Exception as e:
            logger.error(f"❌ Error getting panel: {e}")
            return None

    @staticmethod
    async def get_guild_panels(guild_id: int) -> List[Panel]:
        """
        جلب لوحات السيرفر | Get guild panels
        """
        try:
            rows = await db.fetch_all(
                "SELECT * FROM panels WHERE guild_id = ? ORDER BY created_at DESC",
                (guild_id,)
            )
            return [Panel(*row) for row in rows]
        except Exception as e:
            logger.error(f"❌ Error getting guild panels: {e}")
            return []

    @staticmethod
    async def update(panel_id: int, **kwargs) -> bool:
        """
        تحديث لوحة | Update panel
        """
        try:
            allowed_fields = {
                'name', 'message_id', 'channel_id', 'embed_title',
                'embed_description', 'embed_color', 'embed_image_url',
                'embed_thumbnail_url', 'embed_banner_url', 'embed_footer',
                'embed_author', 'enabled'
            }
            
            fields = {k: v for k, v in kwargs.items() if k in allowed_fields}
            if not fields:
                return False
            
            set_clause = ', '.join([f"{k} = ?" for k in fields.keys()])
            values = list(fields.values()) + [panel_id]
            
            await db.execute(
                f"UPDATE panels SET {set_clause} WHERE id = ?",
                tuple(values)
            )
            return True
        except Exception as e:
            logger.error(f"❌ Error updating panel: {e}")
            return False


class LogRepository:
    """
    مستودع السجلات | Log Repository
    """

    @staticmethod
    async def create(
        guild_id: int,
        action_type: str,
        user_id: int,
        target_id: Optional[int] = None,
        target_type: Optional[str] = None,
        details: Optional[str] = None
    ) -> bool:
        """
        إنشاء سجل جديد | Create new log
        """
        try:
            await db.execute(
                """
                INSERT INTO logs (guild_id, action_type, user_id, target_id, target_type, details)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (guild_id, action_type, user_id, target_id, target_type, details)
            )
            return True
        except Exception as e:
            logger.error(f"❌ Error creating log: {e}")
            return False

    @staticmethod
    async def get_guild_logs(guild_id: int, limit: int = 50) -> List[Log]:
        """
        جلب سجلات السيرفر | Get guild logs
        """
        try:
            rows = await db.fetch_all(
                "SELECT * FROM logs WHERE guild_id = ? ORDER BY created_at DESC LIMIT ?",
                (guild_id, limit)
            )
            return [Log(*row) for row in rows]
        except Exception as e:
            logger.error(f"❌ Error getting guild logs: {e}")
            return []


class RatingRepository:
    """
    مستودع التقييمات | Rating Repository
    """

    @staticmethod
    async def create(
        ticket_id: int,
        rating: int,
        comment: Optional[str] = None,
        anonymous: bool = False
    ) -> bool:
        """
        إنشاء تقييم جديد | Create new rating
        """
        try:
            await db.execute(
                """
                INSERT INTO ratings (ticket_id, rating, comment, anonymous)
                VALUES (?, ?, ?, ?)
                """,
                (ticket_id, rating, comment, anonymous)
            )
            return True
        except Exception as e:
            logger.error(f"❌ Error creating rating: {e}")
            return False

    @staticmethod
    async def get_ticket_rating(ticket_id: int) -> Optional[Rating]:
        """
        جلب تقييم التيكت | Get ticket rating
        """
        try:
            row = await db.fetch_one(
                "SELECT * FROM ratings WHERE ticket_id = ?",
                (ticket_id,)
            )
            if row:
                return Rating(*row)
            return None
        except Exception as e:
            logger.error(f"❌ Error getting rating: {e}")
            return None
