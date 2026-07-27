"""
خدمة التيكتات | Ticket Service
"""

from typing import Optional, List
from datetime import datetime
from database.repositories import (
    TicketRepository, TicketTypeRepository, UserRepository,
    LogRepository, RatingRepository
)
from utils.logger import get_logger

logger = get_logger(__name__)


class TicketService:
    """
    خدمة إدارة التيكتات | Ticket Management Service
    """

    @staticmethod
    async def create_ticket(
        guild_id: int,
        ticket_type_id: int,
        channel_id: int,
        user_id: int,
        username: str,
        user_avatar: Optional[str] = None
    ) -> Optional[int]:
        """
        إنشاء تيكت جديد | Create new ticket
        """
        try:
            # تحديث بيانات المستخدم
            await UserRepository.create_or_update(user_id, username, user_avatar)

            # حساب رقم التيكت
            ticket_count = await TicketRepository.count_by_status(guild_id, "open")
            ticket_count += await TicketRepository.count_by_status(guild_id, "closed")
            count = ticket_count + 1

            # إنشاء التيكت
            ticket_id = await TicketRepository.create(
                guild_id,
                ticket_type_id,
                channel_id,
                user_id,
                count
            )

            if ticket_id:
                # تسجيل الحدث
                await LogRepository.create(
                    guild_id,
                    "ticket_created",
                    user_id,
                    ticket_id,
                    "ticket",
                    f"تم إنشاء تيكت جديد في القناة {channel_id}"
                )
                logger.info(f"✅ Ticket created: {ticket_id}")
                return ticket_id
            
            return None
        except Exception as e:
            logger.error(f"❌ Error creating ticket: {e}")
            return None

    @staticmethod
    async def close_ticket(
        ticket_id: int,
        user_id: int,
        reason: Optional[str] = None
    ) -> bool:
        """
        إغلاق تيكت | Close ticket
        """
        try:
            ticket = await TicketRepository.get(ticket_id)
            if not ticket:
                return False

            # تحديث حالة التيكت
            success = await TicketRepository.update_status(ticket_id, "closed")

            if success:
                # تسجيل الحدث
                details = f"تم إغلاق التيكت"
                if reason:
                    details += f": {reason}"

                await LogRepository.create(
                    ticket.guild_id,
                    "ticket_closed",
                    user_id,
                    ticket_id,
                    "ticket",
                    details
                )
                logger.info(f"✅ Ticket closed: {ticket_id}")
                return True

            return False
        except Exception as e:
            logger.error(f"❌ Error closing ticket: {e}")
            return False

    @staticmethod
    async def reopen_ticket(
        ticket_id: int,
        user_id: int,
        reason: Optional[str] = None
    ) -> bool:
        """
        إعادة فتح تيكت | Reopen ticket
        """
        try:
            ticket = await TicketRepository.get(ticket_id)
            if not ticket:
                return False

            # تحديث حالة التيكت
            success = await TicketRepository.update_status(ticket_id, "open")

            if success:
                # تسجيل الحدث
                details = f"تم إعادة فتح التيكت"
                if reason:
                    details += f": {reason}"

                await LogRepository.create(
                    ticket.guild_id,
                    "ticket_reopened",
                    user_id,
                    ticket_id,
                    "ticket",
                    details
                )
                logger.info(f"✅ Ticket reopened: {ticket_id}")
                return True

            return False
        except Exception as e:
            logger.error(f"❌ Error reopening ticket: {e}")
            return False

    @staticmethod
    async def claim_ticket(
        ticket_id: int,
        user_id: int,
        username: str,
        user_avatar: Optional[str] = None
    ) -> bool:
        """
        استلام تيكت | Claim ticket
        """
        try:
            # تحديث بيانات المستخدم
            await UserRepository.create_or_update(user_id, username, user_avatar)

            ticket = await TicketRepository.get(ticket_id)
            if not ticket:
                return False

            # استلام التيكت
            success = await TicketRepository.claim(ticket_id, user_id)

            if success:
                # تسجيل الحدث
                await LogRepository.create(
                    ticket.guild_id,
                    "ticket_claimed",
                    user_id,
                    ticket_id,
                    "ticket",
                    f"تم استلام التيكت من قبل {username}"
                )
                logger.info(f"✅ Ticket claimed: {ticket_id}")
                return True

            return False
        except Exception as e:
            logger.error(f"❌ Error claiming ticket: {e}")
            return False

    @staticmethod
    async def unclaim_ticket(
        ticket_id: int,
        user_id: int
    ) -> bool:
        """
        إلغاء استلام تيكت | Unclaim ticket
        """
        try:
            ticket = await TicketRepository.get(ticket_id)
            if not ticket:
                return False

            # إلغاء الاستلام
            success = await TicketRepository.unclaim(ticket_id)

            if success:
                # تسجيل الحدث
                await LogRepository.create(
                    ticket.guild_id,
                    "ticket_unclaimed",
                    user_id,
                    ticket_id,
                    "ticket",
                    "تم إلغاء استلام التيكت"
                )
                logger.info(f"✅ Ticket unclaimed: {ticket_id}")
                return True

            return False
        except Exception as e:
            logger.error(f"❌ Error unclaiming ticket: {e}")
            return False

    @staticmethod
    async def get_ticket_info(ticket_id: int) -> Optional[dict]:
        """
        الحصول على معلومات التيكت | Get ticket information
        """
        try:
            ticket = await TicketRepository.get(ticket_id)
            if not ticket:
                return None

            ticket_type = await TicketTypeRepository.get(ticket.ticket_type_id)
            user = await UserRepository.get(ticket.user_id)
            claimed_by_user = None
            
            if ticket.claimed_by:
                claimed_by_user = await UserRepository.get(ticket.claimed_by)

            return {
                "id": ticket.id,
                "guild_id": ticket.guild_id,
                "type": ticket_type.name if ticket_type else "Unknown",
                "channel_id": ticket.channel_id,
                "user": user.username if user else "Unknown",
                "claimed_by": claimed_by_user.username if claimed_by_user else None,
                "status": ticket.status,
                "count": ticket.count,
                "created_at": ticket.created_at,
                "closed_at": ticket.closed_at,
            }
        except Exception as e:
            logger.error(f"❌ Error getting ticket info: {e}")
            return None

    @staticmethod
    async def rate_ticket(
        ticket_id: int,
        rating: int,
        comment: Optional[str] = None,
        anonymous: bool = False
    ) -> bool:
        """
        تقييم تيكت | Rate ticket
        """
        try:
            if rating < 1 or rating > 5:
                logger.error("❌ Invalid rating value")
                return False

            success = await RatingRepository.create(
                ticket_id,
                rating,
                comment,
                anonymous
            )

            if success:
                logger.info(f"✅ Ticket rated: {ticket_id}")
                return True

            return False
        except Exception as e:
            logger.error(f"❌ Error rating ticket: {e}")
            return False

    @staticmethod
    async def get_guild_statistics(guild_id: int) -> dict:
        """
        الحصول على إحصائيات السيرفر | Get guild statistics
        """
        try:
            open_count = await TicketRepository.count_by_status(guild_id, "open")
            closed_count = await TicketRepository.count_by_status(guild_id, "closed")
            total_count = open_count + closed_count

            tickets = await TicketRepository.get_guild_tickets(guild_id)

            return {
                "total_tickets": total_count,
                "open_tickets": open_count,
                "closed_tickets": closed_count,
                "average_claim_time": None,
                "average_close_time": None,
                "most_used_type": None,
                "ticket_types_count": len(await TicketTypeRepository.get_guild_types(guild_id)),
            }
        except Exception as e:
            logger.error(f"❌ Error getting statistics: {e}")
            return {}
