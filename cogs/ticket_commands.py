"""
أوامر إدارة التيكتات | Ticket Management Commands
"""

import discord
from discord.ext import commands
from discord import app_commands
from services.ticket_service import TicketService
from services.settings_service import SettingsService, RolePermissions
from database.repositories import TicketRepository, TicketTypeRepository
from utils.logger import get_logger

logger = get_logger(__name__)


class TicketCommands(commands.Cog):
    """
    أوامر التيكتات | Ticket Commands
    """

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="create_ticket_type", description="إنشاء نوع تيكت جديد")
    @app_commands.describe(
        name="اسم النوع",
        description="وصف النوع",
        emoji="الرمز التعبيري"
    )
    async def create_ticket_type(
        self,
        interaction: discord.Interaction,
        name: str,
        description: str = None,
        emoji: str = None
    ):
        """
        إنشاء نوع تيكت جديد | Create new ticket type
        """
        try:
            # التحقق من الصلاحيات
            if not await RolePermissions.check_permission(
                interaction.guild.id,
                interaction.user.id,
                "manage_types",
                interaction.user.roles
            ):
                await interaction.response.send_message(
                    "❌ ليس لديك صلاحية لإنشاء أنواع تيكتات",
                    ephemeral=True
                )
                return

            # إنشاء النوع
            type_id = await TicketTypeRepository.create(
                interaction.guild.id,
                name,
                description,
                emoji
            )

            if type_id:
                await interaction.response.send_message(
                    f"✅ تم إنشاء نوع التيكت: **{name}**",
                    ephemeral=True
                )
                logger.info(f"Ticket type created: {type_id}")
            else:
                await interaction.response.send_message(
                    "❌ حدث خطأ أثناء إنشاء النوع",
                    ephemeral=True
                )
        except Exception as e:
            logger.error(f"Error creating ticket type: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )

    @app_commands.command(name="close_ticket", description="إغلاق التيكت الحالي")
    @app_commands.describe(reason="السبب")
    async def close_ticket(
        self,
        interaction: discord.Interaction,
        reason: str = None
    ):
        """
        إغلاق التيكت الحالي | Close current ticket
        """
        try:
            # الحصول على معلومات التيكت من معرف القناة
            ticket = await TicketRepository.get_by_channel(interaction.channel.id)

            if not ticket:
                await interaction.response.send_message(
                    "❌ هذه القناة ليست تيكت",
                    ephemeral=True
                )
                return

            # إغلاق التيكت
            success = await TicketService.close_ticket(
                ticket.id,
                interaction.user.id,
                reason
            )

            if success:
                await interaction.response.send_message(
                    f"✅ تم إغلاق التيكت بنجاح",
                    ephemeral=True
                )
                logger.info(f"Ticket closed: {ticket.id}")
            else:
                await interaction.response.send_message(
                    "❌ حدث خطأ أثناء إغلاق التيكت",
                    ephemeral=True
                )
        except Exception as e:
            logger.error(f"Error closing ticket: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )

    @app_commands.command(name="claim_ticket", description="استلام التيكت الحالي")
    async def claim_ticket(self, interaction: discord.Interaction):
        """
        استلام التيكت الحالي | Claim current ticket
        """
        try:
            # الحصول على معلومات التيكت
            ticket = await TicketRepository.get_by_channel(interaction.channel.id)

            if not ticket:
                await interaction.response.send_message(
                    "❌ هذه القناة ليست تيكت",
                    ephemeral=True
                )
                return

            # التحقق من الصلاحيات
            if not await RolePermissions.check_permission(
                interaction.guild.id,
                interaction.user.id,
                "claim_tickets",
                interaction.user.roles
            ):
                await interaction.response.send_message(
                    "❌ ليس لديك صلاحية لاستلام التيكتات",
                    ephemeral=True
                )
                return

            # استلام التيكت
            success = await TicketService.claim_ticket(
                ticket.id,
                interaction.user.id,
                interaction.user.name,
                interaction.user.display_avatar.url
            )

            if success:
                await interaction.response.send_message(
                    f"✅ تم استلام التيكت بنجاح",
                    ephemeral=True
                )
                logger.info(f"Ticket claimed: {ticket.id}")
            else:
                await interaction.response.send_message(
                    "❌ حدث خطأ أثناء استلام التيكت",
                    ephemeral=True
                )
        except Exception as e:
            logger.error(f"Error claiming ticket: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )

    @app_commands.command(name="unclaim_ticket", description="إلغاء استلام التيكت")
    async def unclaim_ticket(self, interaction: discord.Interaction):
        """
        إلغاء استلام التيكت | Unclaim ticket
        """
        try:
            # الحصول على معلومات التيكت
            ticket = await TicketRepository.get_by_channel(interaction.channel.id)

            if not ticket:
                await interaction.response.send_message(
                    "❌ هذه القناة ليست تيكت",
                    ephemeral=True
                )
                return

            # إلغاء الاستلام
            success = await TicketService.unclaim_ticket(
                ticket.id,
                interaction.user.id
            )

            if success:
                await interaction.response.send_message(
                    f"✅ تم إلغاء استلام التيكت",
                    ephemeral=True
                )
            else:
                await interaction.response.send_message(
                    "❌ حدث خطأ أثناء إلغاء الاستلام",
                    ephemeral=True
                )
        except Exception as e:
            logger.error(f"Error unclaiming ticket: {e}")
            await interaction.response.send_message(
                "❌ حدث خطأ في الخادم",
                ephemeral=True
            )


async def setup(bot: commands.Bot):
    """
    تحميل الـ Cog | Load cog
    """
    await bot.add_cog(TicketCommands(bot))
