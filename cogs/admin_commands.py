"""
أوامر الإدارة | Admin Commands
"""

import discord
from discord.ext import commands
from discord import app_commands
from services.settings_service import SettingsService, RolePermissions
from database.repositories import (
    TicketTypeRepository, PanelRepository, LogRepository
)
from utils.logger import get_logger

logger = get_logger(__name__)


class AdminCommands(commands.Cog):
    """
    أوامر الإدارة | Admin Commands
    """

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="set_language", description="تغيير لغة السيرفر")
    @app_commands.describe(language="اللغة (ar/en)")
    @app_commands.choices(language=[
        app_commands.Choice(name="العربية", value="ar"),
        app_commands.Choice(name="English", value="en")
    ])
    async def set_language(
        self,
        interaction: discord.Interaction,
        language: str
    ):
        """
        تغيير لغة السيرفر | Change server language
        """
        try:
            # التحقق من الصلاحيات
            if interaction.user.id != interaction.guild.owner_id:
                await interaction.response.send_message(
                    "❌ فقط صاحب السيرفر يمكنه تغيير اللغة",
                    ephemeral=True
                )
                return

            # تحديث اللغة
            success = await SettingsService.set_setting(
                interaction.guild.id,
                "language",
                language
            )

            if success:
                lang_name = "العربية" if language == "ar" else "English"
                await interaction.response.send_message(
                    f"✅ تم تغيير اللغة إلى: **{lang_name}**",
                    ephemeral=True
                )
                logger.info(f"Language changed to {language} for guild {interaction.guild.id}")
            else:
                await interaction.response.send_message(
                    "❌ حدث خطأ أثناء تغيير اللغة",
                    ephemeral=True
                )
        except Exception as e:
            logger.error(f"Error setting language: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )

    @app_commands.command(name="create_panel", description="إنشاء لوحة تيكتات")
    @app_commands.describe(
        name="اسم اللوحة",
        title="عنوان اللوحة",
        description="وصف اللوحة"
    )
    async def create_panel(
        self,
        interaction: discord.Interaction,
        name: str,
        title: str = None,
        description: str = None
    ):
        """
        إنشاء لوحة تيكتات | Create ticket panel
        """
        try:
            # التحقق من الصلاحيات
            if not await RolePermissions.check_permission(
                interaction.guild.id,
                interaction.user.id,
                "manage_panels",
                interaction.user.roles
            ):
                await interaction.response.send_message(
                    "❌ ليس لديك صلاحية لإنشاء اللوحات",
                    ephemeral=True
                )
                return

            # إنشاء اللوحة
            panel_id = await PanelRepository.create(
                interaction.guild.id,
                name,
                title,
                description
            )

            if panel_id:
                await interaction.response.send_message(
                    f"✅ تم إنشاء لوحة جديدة: **{name}**",
                    ephemeral=True
                )
                logger.info(f"Panel created: {panel_id}")
            else:
                await interaction.response.send_message(
                    "❌ حدث خطأ أثناء إنشاء اللوحة",
                    ephemeral=True
                )
        except Exception as e:
            logger.error(f"Error creating panel: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )

    @app_commands.command(name="list_ticket_types", description="عرض قائمة أنواع التيكتات")
    async def list_ticket_types(self, interaction: discord.Interaction):
        """
        عرض قائمة أنواع التيكتات | List ticket types
        """
        try:
            types = await TicketTypeRepository.get_guild_types(interaction.guild.id)

            if not types:
                await interaction.response.send_message(
                    "❌ لا توجد أنواع تيكتات في هذا السيرفر",
                    ephemeral=True
                )
                return

            # إنشاء Embed
            embed = discord.Embed(
                title="📋 أنواع التيكتات",
                description=f"إجمالي الأنواع: {len(types)}",
                color=discord.Color.blue()
            )

            for ticket_type in types:
                emoji = ticket_type.emoji or "🎫"
                status = "✅ مفعل" if ticket_type.enabled else "❌ معطل"
                embed.add_field(
                    name=f"{emoji} {ticket_type.name}",
                    value=f"{ticket_type.description or 'بدون وصف'}\n{status}",
                    inline=False
                )

            await interaction.response.send_message(embed=embed, ephemeral=True)
        except Exception as e:
            logger.error(f"Error listing ticket types: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )

    @app_commands.command(name="guild_stats", description="عرض إحصائيات السيرفر")
    async def guild_stats(self, interaction: discord.Interaction):
        """
        عرض إحصائيات السيرفر | Show guild statistics
        """
        try:
            from services.ticket_service import TicketService
            
            stats = await TicketService.get_guild_statistics(interaction.guild.id)
            types = await TicketTypeRepository.get_guild_types(interaction.guild.id)

            embed = discord.Embed(
                title="📊 إحصائيات السيرفر",
                description=f"اسم السيرفر: **{interaction.guild.name}**",
                color=discord.Color.green()
            )

            embed.add_field(
                name="📈 التيكتات",
                value=f"إجمالي: {stats.get('total_tickets', 0)}\n"
                      f"مفتوحة: {stats.get('open_tickets', 0)}\n"
                      f"مغلقة: {stats.get('closed_tickets', 0)}",
                inline=False
            )

            embed.add_field(
                name="🏷️ أنواع التيكتات",
                value=f"العدد: {len(types)}",
                inline=True
            )

            embed.add_field(
                name="👥 الأعضاء",
                value=f"العدد: {interaction.guild.member_count}",
                inline=True
            )

            await interaction.response.send_message(embed=embed, ephemeral=True)
        except Exception as e:
            logger.error(f"Error getting guild stats: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )

    @app_commands.command(name="guild_settings", description="عرض إعدادات السيرفر")
    async def guild_settings(self, interaction: discord.Interaction):
        """
        عرض إعدادات السيرفر | Show guild settings
        """
        try:
            # التحقق من الصلاحيات
            if interaction.user.id != interaction.guild.owner_id:
                await interaction.response.send_message(
                    "❌ فقط صاحب السيرفر يمكنه عرض الإعدادات",
                    ephemeral=True
                )
                return

            settings = await SettingsService.get_all_settings(interaction.guild.id)

            embed = discord.Embed(
                title="⚙️ إعدادات السيرفر",
                description=f"إعدادات السيرفر: **{interaction.guild.name}**",
                color=discord.Color.gold()
            )

            for key, value in settings.items():
                embed.add_field(
                    name=key.replace("_", " ").title(),
                    value=str(value),
                    inline=True
                )

            await interaction.response.send_message(embed=embed, ephemeral=True)
        except Exception as e:
            logger.error(f"Error getting guild settings: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )

    @app_commands.command(name="help", description="عرض قائمة الأوامر")
    async def help_command(self, interaction: discord.Interaction):
        """
        عرض قائمة الأوامر | Show help menu
        """
        try:
            embed = discord.Embed(
                title="📚 قائمة الأوامر",
                description="جميع أوامر البوت المتاحة",
                color=discord.Color.purple()
            )

            embed.add_field(
                name="🎫 أوامر التيكتات",
                value="```\n/create_ticket_type - إنشاء نوع تيكت\n"
                      "/close_ticket - إغلاق التيكت\n"
                      "/claim_ticket - استلام التيكت\n"
                      "/unclaim_ticket - إلغاء الاستلام```",
                inline=False
            )

            embed.add_field(
                name="⚙️ أوامر الإدارة",
                value="```\n/set_language - تغيير اللغة\n"
                      "/create_panel - إنشاء لوحة\n"
                      "/list_ticket_types - عرض الأنواع\n"
                      "/guild_stats - الإحصائيات\n"
                      "/guild_settings - الإعدادات```",
                inline=False
            )

            embed.set_footer(text="استخدم الأوامر مع / للبدء")

            await interaction.response.send_message(embed=embed, ephemeral=True)
        except Exception as e:
            logger.error(f"Error showing help: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )


async def setup(bot: commands.Bot):
    """
    تحميل الـ Cog | Load cog
    """
    await bot.add_cog(AdminCommands(bot))
