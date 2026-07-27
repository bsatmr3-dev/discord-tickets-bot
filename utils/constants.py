"""
النصوص والثوابت | Strings and Constants
"""

from typing import Dict


class Strings:
    """جميع النصوص المستخدمة في البوت | All bot strings"""

    # Common
    LANGUAGE = {
        "ar": {
            # Buttons
            "claim": "استلام",
            "unclaim": "إلغاء الاستلام",
            "close": "إغلاق",
            "reopen": "فتح مجددًا",
            "delete": "حذف",
            "lock": "قفل",
            "unlock": "فتح",
            "transfer": "تحويل",
            "add_member": "إضافة عضو",
            "remove_member": "إزالة عضو",
            "rename": "إعادة تسمية",
            "pin": "تثبيت",
            "priority": "الأولوية",
            
            # Messages
            "ticket_created": "تم إنشاء التيكت بنجاح",
            "ticket_closed": "تم إغلاق التيكت",
            "ticket_reopened": "تم فتح التيكت مجددًا",
            "ticket_claimed": "تم استلام التيكت",
            "ticket_unclaimed": "تم إلغاء استلام التيكت",
            "ticket_deleted": "تم حذف التيكت",
            
            # Errors
            "error_not_found": "لم يتم العثور على",
            "error_already_exists": "موجود بالفعل",
            "error_permission_denied": "ليس لديك الصلاحية",
            "error_invalid_input": "المدخل غير صحيح",
            "error_database": "خطأ في قاعدة البيانات",
        },
        "en": {
            # Buttons
            "claim": "Claim",
            "unclaim": "Unclaim",
            "close": "Close",
            "reopen": "Reopen",
            "delete": "Delete",
            "lock": "Lock",
            "unlock": "Unlock",
            "transfer": "Transfer",
            "add_member": "Add Member",
            "remove_member": "Remove Member",
            "rename": "Rename",
            "pin": "Pin",
            "priority": "Priority",
            
            # Messages
            "ticket_created": "Ticket created successfully",
            "ticket_closed": "Ticket closed",
            "ticket_reopened": "Ticket reopened",
            "ticket_claimed": "Ticket claimed",
            "ticket_unclaimed": "Ticket unclaimed",
            "ticket_deleted": "Ticket deleted",
            
            # Errors
            "error_not_found": "Not found",
            "error_already_exists": "Already exists",
            "error_permission_denied": "Permission denied",
            "error_invalid_input": "Invalid input",
            "error_database": "Database error",
        }
    }

    @classmethod
    def get(cls, key: str, language: str = "ar") -> str:
        """احصل على نص محدد | Get specific string"""
        try:
            return cls.LANGUAGE[language][key]
        except KeyError:
            return key
