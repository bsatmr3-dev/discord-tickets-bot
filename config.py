"""
معدات المشروع الرئيسية
Project Configuration
"""

import os
from dotenv import load_dotenv
from typing import Optional
from pathlib import Path

# Load environment variables
load_dotenv()

# Paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
TRANSCRIPTS_DIR = BASE_DIR / "transcripts"

# Create necessary directories
for directory in [DATA_DIR, LOGS_DIR, TRANSCRIPTS_DIR]:
    directory.mkdir(exist_ok=True)


class BotConfig:
    """إعدادات البوت | Bot Configuration"""

    # Discord
    TOKEN: str = os.getenv("DISCORD_TOKEN", "")
    BOT_PREFIX: str = os.getenv("BOT_PREFIX", "/")
    BOT_ACTIVITY: str = os.getenv("BOT_ACTIVITY", "مساعدة في التيكتات | Ticket Support")

    # Database
    DATABASE_TYPE: str = os.getenv("DATABASE_TYPE", "sqlite")
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{DATA_DIR}/tickets.db")

    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", str(LOGS_DIR / "bot.log"))

    # Features
    ENABLE_AUTO_CLOSE: bool = os.getenv("ENABLE_AUTO_CLOSE", "true").lower() == "true"
    AUTO_CLOSE_DAYS: int = int(os.getenv("AUTO_CLOSE_DAYS", "7"))
    ENABLE_AUTO_DELETE: bool = os.getenv("ENABLE_AUTO_DELETE", "true").lower() == "true"
    AUTO_DELETE_DAYS: int = int(os.getenv("AUTO_DELETE_DAYS", "30"))
    ENABLE_AUTO_ARCHIVE: bool = os.getenv("ENABLE_AUTO_ARCHIVE", "true").lower() == "true"
    ENABLE_AUTO_TRANSCRIPT: bool = os.getenv("ENABLE_AUTO_TRANSCRIPT", "true").lower() == "true"

    # Security
    ENABLE_RATE_LIMIT: bool = os.getenv("ENABLE_RATE_LIMIT", "true").lower() == "true"
    RATE_LIMIT_COOLDOWN: int = int(os.getenv("RATE_LIMIT_COOLDOWN", "5"))
    ENABLE_BLACKLIST: bool = os.getenv("ENABLE_BLACKLIST", "true").lower() == "true"


class DashboardConfig:
    """إعدادات لوحة التحكم | Dashboard Configuration"""

    HOST: str = os.getenv("DASHBOARD_HOST", "0.0.0.0")
    PORT: int = int(os.getenv("DASHBOARD_PORT", "8000"))
    SECRET_KEY: str = os.getenv("DASHBOARD_SECRET_KEY", "your_secret_key_here")
    URL: str = os.getenv("DASHBOARD_URL", "http://localhost:8000")

    # Discord OAuth2
    DISCORD_CLIENT_ID: str = os.getenv("DISCORD_CLIENT_ID", "")
    DISCORD_CLIENT_SECRET: str = os.getenv("DISCORD_CLIENT_SECRET", "")
    DISCORD_REDIRECT_URI: str = os.getenv("DISCORD_REDIRECT_URI", "http://localhost:8000/auth/callback")


class Constants:
    """الثوابت | Constants"""

    # Colors
    COLOR_SUCCESS = 0x2ECC71  # أخضر | Green
    COLOR_ERROR = 0xE74C3C  # أحمر | Red
    COLOR_WARNING = 0xF39C12  # أصفر | Orange
    COLOR_INFO = 0x3498DB  # أزرق | Blue

    # Languages
    LANGUAGE_AR = "ar"
    LANGUAGE_EN = "en"
    DEFAULT_LANGUAGE = LANGUAGE_AR

    # Permissions
    PERMISSIONS = {
        "view_tickets": "عرض التيكتات",
        "create_tickets": "إنشاء تيكتات",
        "claim_tickets": "استلام التيكتات",
        "close_tickets": "إغلاق التيكتات",
        "delete_tickets": "حذف التيكتات",
        "manage_tickets": "إدارة التيكتات",
        "manage_panels": "إدارة اللوحات",
        "manage_types": "إدارة الأنواع",
        "manage_settings": "إدارة الإعدادات",
        "view_stats": "عرض الإحصائيات",
    }

    # Role Levels
    ROLE_LEVELS = {
        "owner": 5,
        "administrator": 4,
        "moderator": 3,
        "senior_support": 2,
        "support": 1,
        "user": 0,
    }

    # Ticket Status
    TICKET_STATUS = {
        "open": "مفتوح",
        "closed": "مغلق",
        "locked": "مقفول",
        "archived": "مؤرشف",
    }
