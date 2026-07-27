# بوت التيكتات الاحترافي 🎫

> بوت Discord احترافي متكامل لإدارة نظام التيكتات بسهولة وكفاءة عالية

## 📋 المميزات

### 🎯 نظام التيكتات
- ✅ إنشاء أنواع تيكتات غير محدودة وقابلة للتخصيص
- ✅ لوحات (Panels) احترافية مع دعم أزرار وقوائم
- ✅ أوامر Slash Commands فقط
- ✅ تخصيص كامل للألوان والصور والأوصاف

### 🔧 التحكم والإدارة
- ✅ 10 أزرار احترافية (Claim, Transfer, Close, Lock, الخ)
- ✅ نظام صلاحيات متعدد المستويات
- ✅ سجلات شاملة لجميع العمليات
- ✅ نظام Blacklist و Whitelist

### 📊 الإحصائيات والتقارير
- ✅ إحصائيات تفصيلية
- ✅ Leaderboard للموظفين
- ✅ تقييم العملاء
- ✅ متوسط أوقات الرد والإغلاق

### 🌐 لوحة التحكم (Dashboard)
- ✅ واجهة عربية كاملة
- ✅ إدارة كاملة من الويب
- ✅ تسجيل دخول Discord OAuth2
- ✅ Responsive لجميع الأجهزة
- ✅ وضع ليلي

### 📁 النسخ الاحتياطية
- ✅ نسخ احتياطي تلقائي
- ✅ استعادة النسخ
- ✅ تصدير واستيراد الإعدادات

## 🚀 البدء السريع

### المتطلبات
- Python 3.12+
- Discord Bot Token
- Discord Server للاختبار

### التثبيت

```bash
# استنساخ المشروع
git clone https://github.com/bsatmr3-dev/discord-tickets-bot.git
cd discord-tickets-bot

# إنشاء بيئة افتراضية
python -m venv venv
source venv/bin/activate  # على Linux/Mac
# أو
venv\Scripts\activate  # على Windows

# تثبيت المتطلبات
pip install -r requirements.txt

# إعداد ملف البيئة
cp .env.example .env
# ثم عدّل .env وأضف بيانات بوتك

# تشغيل البوت
python main.py
```

## 🐳 Docker

```bash
# بناء الصورة
docker build -t discord-tickets-bot .

# تشغيل الحاوية
docker run -d --env-file .env --name tickets-bot discord-tickets-bot
```

## 📁 هيكل المشروع

```
discord-tickets-bot/
├── main.py                 # نقطة الدخول الرئيسية
├── config.py               # إعدادات المشروع
├── requirements.txt        # المتطلبات
├── .env.example           # مثال على ملف البيئة
├── .gitignore             # استثناءات Git
│
├── bot/                   # ملفات البوت الرئيسية
│   ├── __init__.py
│   ├── client.py          # عميل البوت الأساسي
│   ├── errors.py          # معالجات الأخطاء
│   └── utils.py           # دوال مساعدة عامة
│
├── cogs/                  # نظام Cogs
│   ├── __init__.py
│   ├── commands/          # أوامر Slash
│   │   ├── __init__.py
│   │   ├── setup.py       # أوامر الإعدادات
│   │   ├── tickets.py     # أوامر التيكتات
│   │   ├── panels.py      # أوامر اللوحات
│   │   ├── admin.py       # أوامر الإدارة
│   │   └── stats.py       # أوامر الإحصائيات
│   │
│   ├── events/            # معالجات الأحداث
│   │   ├── __init__.py
│   │   ├── tickets.py     # أحداث التيكتات
│   │   ├── buttons.py     # أحداث الأزرار
│   │   └── modals.py      # أحداث النماذج
│   │
│   └── tasks/             # المهام الدورية
│       ├── __init__.py
│       └── auto_tasks.py  # المهام التلقائية
│
├── database/              # قاعدة البيانات
│   ├── __init__.py
│   ├── connection.py      # اتصال قاعدة البيانات
│   ├── models.py          # نماذج البيانات
│   └── migrations/        # ترحيلات قاعدة البيانات
│
├── dashboard/             # لوحة التحكم
│   ├── __init__.py
│   ├── main.py            # تطبيق FastAPI
│   ├── auth.py            # نظام المصادقة
│   ├── routes/            # المسارات
│   │   ├── __init__.py
│   │   ├── panels.py      # مسارات اللوحات
│   │   ├── tickets.py     # مسارات التيكتات
│   │   ├── types.py       # مسارات أنواع التيكتات
│   │   ├── stats.py       # مسارات الإحصائيات
│   │   └── settings.py    # مسارات الإعدادات
│   │
│   ├── templates/         # قوالب HTML
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── dashboard.html
│   │   ├── panels.html
│   │   ├── tickets.html
│   │   └── settings.html
│   │
│   └── static/            # ملفات ثابتة
│       ├── css/
│       ├── js/
│       └── uploads/
│
├── services/              # الخدمات
│   ├── __init__.py
│   ├── ticket_service.py  # خدمة التيكتات
│   ├── panel_service.py   # خدمة اللوحات
│   ├── user_service.py    # خدمة المستخدمين
│   ├── log_service.py     # خدمة السجلات
│   └── transcript_service.py  # خدمة النسخ
│
├── utils/                 # أدوات مساعدة
│   ├── __init__.py
│   ├── logger.py          # نظام السجلات
│   ├── validators.py      # التحقق من البيانات
│   ├── formatters.py      # تنسيق البيانات
│   ├── decorators.py      # Decorators
│   └── constants.py       # الثوابت
│
├── data/                  # ملفات البيانات
│   ├── tickets.db         # قاعدة البيانات
│   └── backups/           # النسخ الاحتياطية
│
├── logs/                  # السجلات
│   └── bot.log
│
├── Dockerfile
├── docker-compose.yml
└── docs/                  # التوثيق
    └── API.md
```

## 🔑 الأوامر الرئيسية

### إدارة التيكتات
```
/ticket-type create     - إنشاء نوع تيكت جديد
/ticket-type edit       - تعديل نوع تيكت
/ticket-type delete     - حذف نوع تيكت
/ticket-type list       - قائمة أنواع التيكتات
```

### إدارة اللوحات
```
/panel create           - إنشاء لوحة جديدة
/panel edit             - تعديل لوحة
/panel delete           - حذف لوحة
/panel list             - قائمة اللوحات
```

### التحكم بالتيكت
```
/ticket close           - إغلاق التيكت
/ticket reopen          - فتح التيكت مجددًا
/ticket claim           - استلام التيكت
/ticket transfer        - تحويل التيكت
/ticket add             - إضافة عضو
/ticket remove          - إزالة عضو
```

### الإحصائيات
```
/stats dashboard        - لوحة الإحصائيات
/stats leaderboard      - ترتيب الموظفين
/stats member           - إحصائيات عضو
```

## 🔐 الأمان

- ✅ التحقق من جميع الصلاحيات
- ✅ Cooldowns و Rate Limits
- ✅ حماية من SQL Injection
- ✅ حماية Token في متغيرات البيئة
- ✅ Audit Logs شاملة
- ✅ Blacklist و Whitelist

## 📊 قاعدة البيانات

المشروع يدعم:
- **SQLite** (الافتراضي للتطوير)
- **PostgreSQL** (للإنتاج)

جميع الاستعلامات async لأداء أفضل.

## 🌍 اللغات المدعومة

- 🇸🇦 العربية (الافتراضية)
- 🇺🇸 الإنجليزية (قريبًا)

## 📞 الدعم والمساعدة

- 📖 [التوثيق الكاملة](./docs)
- 🐛 [تقرير مشكلة](https://github.com/bsatmr3-dev/discord-tickets-bot/issues)
- 💬 [طلب ميزة](https://github.com/bsatmr3-dev/discord-tickets-bot/discussions)

## 📝 الترخيص

هذا المشروع مرخص تحت رخصة MIT.

## ✨ المساهمون

- [@bsatmr3-dev](https://github.com/bsatmr3-dev) - الدولة الأم

---

**صُنع بـ ❤️ للمجتمع العربي**
