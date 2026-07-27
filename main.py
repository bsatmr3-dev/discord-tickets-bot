"""
نقطة الدخول الرئيسية للبوت
Main Entry Point for the Bot
"""

import asyncio
import discord
from discord.ext import commands
from config import BotConfig
from utils.logger import get_logger

logger = get_logger(__name__)


class TicketsBot(commands.Bot):
    """
    بوت التيكتات الرئيسي
    Main Tickets Bot Class
    """

    def __init__(self):
        """إنشاء البوت | Initialize bot"""
        # Create bot with slash commands
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        intents.members = True
        intents.guild_messages = True
        intents.dm_messages = True

        super().__init__(
            command_prefix=BotConfig.BOT_PREFIX,
            intents=intents,
            sync_commands_debug=True,
        )

    async def on_ready(self):
        """عند اتصال البوت | When bot is ready"""
        logger.info(f"✅ Bot connected as {self.user}")
        logger.info(f"📊 Servers: {len(self.guilds)}")
        logger.info(f"👥 Users: {len(list(self.get_all_members()))}")

        # Set activity
        activity = discord.Activity(
            type=discord.ActivityType.playing,
            name=BotConfig.BOT_ACTIVITY,
        )
        await self.change_presence(activity=activity)

    async def on_error(self, event, *args, **kwargs):
        """معالج الأخطاء | Error handler"""
        logger.error(f"Error in {event}: ", exc_info=True)


async def main():
    """تشغيل البوت | Run bot"""
    if not BotConfig.TOKEN:
        logger.error("❌ DISCORD_TOKEN not found in .env")
        return

    bot = TicketsBot()

    try:
        logger.info("🚀 Starting bot...")
        await bot.start(BotConfig.TOKEN)
    except KeyboardInterrupt:
        logger.info("🛑 Bot stopped by user")
    except Exception as e:
        logger.error(f"❌ Error starting bot: {e}")
    finally:
        await bot.close()


if __name__ == "__main__":
    asyncio.run(main())
