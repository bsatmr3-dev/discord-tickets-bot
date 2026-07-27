"""
اتصال قاعدة البيانات | Database Connection
"""

import aiosqlite
import asyncio
from typing import Optional, List, Dict, Any
from pathlib import Path
from config import BotConfig
from utils.logger import get_logger

logger = get_logger(__name__)


class DatabaseConnection:
    """
    إدارة الاتصال بقاعدة البيانات
    Database connection manager
    """

    def __init__(self):
        """إنشاء مثيل من الاتصال | Initialize connection"""
        self.db: Optional[aiosqlite.Connection] = None
        self.db_path = BotConfig.DATABASE_URL.replace("sqlite:///", "")

    async def connect(self) -> None:
        """
        الاتصال بقاعدة البيانات
        Connect to database
        """
        try:
            self.db = await aiosqlite.connect(self.db_path)
            # Enable foreign keys
            await self.db.execute("PRAGMA foreign_keys = ON")
            await self.db.commit()
            logger.info(f"✅ Database connected: {self.db_path}")
        except Exception as e:
            logger.error(f"❌ Failed to connect to database: {e}")
            raise

    async def disconnect(self) -> None:
        """
        قطع الاتصال بقاعدة البيانات
        Disconnect from database
        """
        if self.db:
            await self.db.close()
            logger.info("✅ Database disconnected")

    async def execute(self, query: str, params: tuple = ()) -> None:
        """
        تنفيذ استعلام بدون إرجاع نتائج
        Execute query without returning results

        Args:
            query: الاستعلام | Query
            params: المعاملات | Parameters
        """
        if not self.db:
            raise RuntimeError("Database not connected")

        try:
            await self.db.execute(query, params)
            await self.db.commit()
        except Exception as e:
            logger.error(f"❌ Error executing query: {e}")
            raise

    async def fetch_one(self, query: str, params: tuple = ()) -> Optional[tuple]:
        """
        جلب صف واحد
        Fetch one row

        Args:
            query: الاستعلام | Query
            params: المعاملات | Parameters

        Returns:
            Optional[tuple]: الصف الأول أو None | First row or None
        """
        if not self.db:
            raise RuntimeError("Database not connected")

        try:
            cursor = await self.db.execute(query, params)
            return await cursor.fetchone()
        except Exception as e:
            logger.error(f"❌ Error fetching one: {e}")
            return None

    async def fetch_all(self, query: str, params: tuple = ()) -> List[tuple]:
        """
        جلب جميع الصفوف
        Fetch all rows

        Args:
            query: الاستعلام | Query
            params: المعاملات | Parameters

        Returns:
            List[tuple]: قائمة الصفوف | List of rows
        """
        if not self.db:
            raise RuntimeError("Database not connected")

        try:
            cursor = await self.db.execute(query, params)
            return await cursor.fetchall()
        except Exception as e:
            logger.error(f"❌ Error fetching all: {e}")
            return []

    async def create_tables(self) -> None:
        """
        إنشاء جميع الجداول
        Create all tables
        """
        try:
            logger.info("📊 Creating database tables...")

            # Guilds table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS guilds (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    owner_id INTEGER NOT NULL,
                    language TEXT DEFAULT 'ar',
                    prefix TEXT DEFAULT '/',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

            # Users table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    username TEXT NOT NULL,
                    avatar_url TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

            # Ticket Types table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS ticket_types (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    guild_id INTEGER NOT NULL,
                    name TEXT NOT NULL,
                    description TEXT,
                    emoji TEXT,
                    color INTEGER DEFAULT 3498db,
                    image_url TEXT,
                    thumbnail_url TEXT,
                    category_id INTEGER,
                    channel_name_format TEXT DEFAULT '{user}-{ticket}',
                    welcome_message TEXT,
                    enabled BOOLEAN DEFAULT 1,
                    position INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (guild_id) REFERENCES guilds(id) ON DELETE CASCADE,
                    UNIQUE(guild_id, name)
                )
                """
            )

            # Panels table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS panels (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    guild_id INTEGER NOT NULL,
                    name TEXT NOT NULL,
                    message_id INTEGER,
                    channel_id INTEGER,
                    embed_title TEXT,
                    embed_description TEXT,
                    embed_color INTEGER DEFAULT 3498db,
                    embed_image_url TEXT,
                    embed_thumbnail_url TEXT,
                    embed_banner_url TEXT,
                    embed_footer TEXT,
                    embed_author TEXT,
                    enabled BOOLEAN DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (guild_id) REFERENCES guilds(id) ON DELETE CASCADE,
                    UNIQUE(guild_id, name)
                )
                """
            )

            # Tickets table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS tickets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    guild_id INTEGER NOT NULL,
                    ticket_type_id INTEGER NOT NULL,
                    channel_id INTEGER NOT NULL,
                    user_id INTEGER NOT NULL,
                    claimed_by INTEGER,
                    status TEXT DEFAULT 'open',
                    count INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    closed_at TIMESTAMP,
                    reopened_at TIMESTAMP,
                    FOREIGN KEY (guild_id) REFERENCES guilds(id) ON DELETE CASCADE,
                    FOREIGN KEY (ticket_type_id) REFERENCES ticket_types(id) ON DELETE CASCADE,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (claimed_by) REFERENCES users(id) ON DELETE SET NULL
                )
                """
            )

            # Ratings table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS ratings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticket_id INTEGER NOT NULL,
                    rating INTEGER NOT NULL,
                    comment TEXT,
                    anonymous BOOLEAN DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (ticket_id) REFERENCES tickets(id) ON DELETE CASCADE,
                    UNIQUE(ticket_id)
                )
                """
            )

            # Logs table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    guild_id INTEGER NOT NULL,
                    action_type TEXT NOT NULL,
                    user_id INTEGER NOT NULL,
                    target_id INTEGER,
                    target_type TEXT,
                    details TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (guild_id) REFERENCES guilds(id) ON DELETE CASCADE,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
                """
            )

            # Blacklist table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS blacklist (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    guild_id INTEGER NOT NULL,
                    target_id INTEGER NOT NULL,
                    target_type TEXT NOT NULL,
                    reason TEXT,
                    duration INTEGER,
                    banned_by INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    expires_at TIMESTAMP,
                    FOREIGN KEY (guild_id) REFERENCES guilds(id) ON DELETE CASCADE,
                    FOREIGN KEY (banned_by) REFERENCES users(id) ON DELETE CASCADE
                )
                """
            )

            # Whitelist table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS whitelist (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    guild_id INTEGER NOT NULL,
                    target_id INTEGER NOT NULL,
                    target_type TEXT NOT NULL,
                    added_by INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (guild_id) REFERENCES guilds(id) ON DELETE CASCADE,
                    FOREIGN KEY (added_by) REFERENCES users(id) ON DELETE CASCADE,
                    UNIQUE(guild_id, target_id, target_type)
                )
                """
            )

            # Guild Settings table
            await self.execute(
                """
                CREATE TABLE IF NOT EXISTS guild_settings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    guild_id INTEGER NOT NULL,
                    setting_key TEXT NOT NULL,
                    setting_value TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (guild_id) REFERENCES guilds(id) ON DELETE CASCADE,
                    UNIQUE(guild_id, setting_key)
                )
                """
            )

            logger.info("✅ All database tables created successfully")

        except Exception as e:
            logger.error(f"❌ Error creating tables: {e}")
            raise


# Global database instance
db = DatabaseConnection()
