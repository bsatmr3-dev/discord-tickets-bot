"""
معالجات الأحداث | Event Handlers
"""

import discord
from discord.ext import commands
from services.settings_service import SettingsService
from database.repositories import GuildRepository
from utils.logger import get_logger

logger = get_logger(__name__)


class EventHandlers(commands.Cog):
    """
    معالجات أحداث البوت | Bot Event Handlers
    """

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        """
        حدث جاهزية البوت | Bot ready event
        """
        try:
            logger.info(f"✅ Bot logged in as {self.bot.user}")
            logger.info(f"✅ Bot ID: {self.bot.user.id}")
            logger.info(f"✅ Guilds: {len(self.bot.guilds)}")
            
            # تعيين حالة البوت
            await self.bot.change_presence(
                activity=discord.Activity(
                    type=discord.ActivityType.watching,
                    name="/help للمساعدة"
                )
            )
            logger.info("✅ Bot status updated")
        except Exception as e:
            logger.error(f"❌ Error in on_ready: {e}")

    @commands.Cog.listener()
    async def on_guild_join(self, guild: discord.Guild):
        """
        حدث انضمام البوت لسيرفر | Bot joined guild
        """
        try:
            logger.info(f"✅ Bot joined guild: {guild.name} ({guild.id})")
            
            # تهيئة إعدادات السيرفر
            await SettingsService.initialize_guild(
                guild.id,
                guild.name,
                guild.owner_id
            )
            
            logger.info(f"✅ Guild settings initialized: {guild.id}")
            
            # إرسال رسالة ترحيب
            if guild.system_channel:
                embed = discord.Embed(
                    title="🎉 شكراً لاستخدام Discord Tickets Bot",
                    description="تم تثبيت البوت بنجاح في سيرفرك!",
                    color=discord.Color.green()
                )
                embed.add_field(
                    name="الخطوات التالية",
                    value="1. استخدم `/help` لعرض الأوامر\n"
                          "2. استخدم `/create_ticket_type` لإنشاء نوع تيكت\n"
                          "3. استخدم `/create_panel` لإنشاء لوحة",
                    inline=False
                )
                embed.set_footer(text="للمساعدة: /help")
                
                try:
                    await guild.system_channel.send(embed=embed)
                except discord.Forbidden:
                    logger.warning(f"Cannot send message to {guild.id}")
        except Exception as e:
            logger.error(f"❌ Error in on_guild_join: {e}")

    @commands.Cog.listener()
    async def on_guild_remove(self, guild: discord.Guild):
        """
        حدث مغادرة البوت السيرفر | Bot left guild
        """
        try:
            logger.warning(f"⚠️ Bot removed from guild: {guild.name} ({guild.id})")
        except Exception as e:
            logger.error(f"❌ Error in on_guild_remove: {e}")

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        """
        حدث انضمام عضو | Member joined
        """
        try:
            logger.info(f"✅ Member joined: {member.name} ({member.id}) in {member.guild.name}")
        except Exception as e:
            logger.error(f"❌ Error in on_member_join: {e}")

    @commands.Cog.listener()
    async def on_member_remove(self, member: discord.Member):
        """
        حدث مغادرة عضو | Member left
        """
        try:
            logger.info(f"⚠️ Member left: {member.name} ({member.id}) from {member.guild.name}")
        except Exception as e:
            logger.error(f"❌ Error in on_member_remove: {e}")

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        """
        حدث رسالة جديدة | New message event
        """
        try:
            # تجاهل رسائل البوتات
            if message.author.bot:
                return

            # معالجة الأوامر
            await self.bot.process_commands(message)
        except Exception as e:
            logger.error(f"❌ Error in on_message: {e}")

    @commands.Cog.listener()
    async def on_app_command_error(self, interaction: discord.Interaction, error: Exception):
        """
        معالج أخطاء الأوامر | Command error handler
        """
        try:
            logger.error(f"❌ Command error: {error}")
            
            if not interaction.response.is_done():
                await interaction.response.send_message(
                    f"❌ حدث خطأ أثناء تنفيذ الأمر: {str(error)}",
                    ephemeral=True
                )
        except Exception as e:
            logger.error(f"❌ Error handling command error: {e}")

    @commands.Cog.listener()
    async def on_error(self, event: str, *args, **kwargs):
        """
        معالج الأخطاء العامة | General error handler
        """
        try:
            logger.error(f"❌ Error in event {event}")
        except Exception as e:
            logger.error(f"❌ Error in error handler: {e}")


async def setup(bot: commands.Bot):
    """
    تحميل الـ Cog | Load cog
    """
    await bot.add_cog(EventHandlers(bot))
