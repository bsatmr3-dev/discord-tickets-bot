# Professional Discord Tickets Bot 🎫

> A comprehensive and professional Discord bot for managing a complete ticket system with ease and high efficiency

## 📋 Features

### 🎯 Ticket System
- ✅ Create unlimited customizable ticket types
- ✅ Professional Panels with buttons and select menus
- ✅ Slash Commands only (no prefix)
- ✅ Complete customization (colors, images, descriptions)

### 🔧 Management & Control
- ✅ 10 professional buttons (Claim, Transfer, Close, Lock, etc.)
- ✅ Multi-level permission system
- ✅ Comprehensive logs for all actions
- ✅ Blacklist & Whitelist system

### 📊 Statistics & Reports
- ✅ Detailed statistics
- ✅ Staff leaderboard
- ✅ Customer ratings
- ✅ Average response and close times

### 🌐 Dashboard
- ✅ Fully Arabic interface
- ✅ Complete web management
- ✅ Discord OAuth2 login
- ✅ Responsive design
- ✅ Dark mode support

### 📁 Backups
- ✅ Automatic backups
- ✅ Restore backups
- ✅ Export/Import settings

## 🚀 Quick Start

### Requirements
- Python 3.12+
- Discord Bot Token
- Discord Server for testing

### Installation

```bash
# Clone the repository
git clone https://github.com/bsatmr3-dev/discord-tickets-bot.git
cd discord-tickets-bot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate  # On Windows

# Install requirements
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env and add your bot data

# Run the bot
python main.py
```

## 🐳 Docker

```bash
# Build image
docker build -t discord-tickets-bot .

# Run container
docker run -d --env-file .env --name tickets-bot discord-tickets-bot
```

## 📁 Project Structure

```
discord-tickets-bot/
├── main.py                 # Main entry point
├── config.py               # Configuration
├── requirements.txt        # Dependencies
├── .env.example           # Environment example
├── .gitignore             # Git ignores
│
├── bot/                   # Main bot files
├── cogs/                  # Cogs system
├── database/              # Database
├── dashboard/             # Web dashboard
├── services/              # Services
├── utils/                 # Utilities
├── data/                  # Data files
├── logs/                  # Logs
├── Dockerfile
└── docs/                  # Documentation
```

## 🔑 Main Commands

### Ticket Management
```
/ticket-type create     - Create new ticket type
/ticket-type edit       - Edit ticket type
/ticket-type delete     - Delete ticket type
/ticket-type list       - List ticket types
```

### Panel Management
```
/panel create           - Create new panel
/panel edit             - Edit panel
/panel delete           - Delete panel
/panel list             - List panels
```

### Ticket Control
```
/ticket close           - Close ticket
/ticket reopen          - Reopen ticket
/ticket claim           - Claim ticket
/ticket transfer        - Transfer ticket
/ticket add             - Add member
/ticket remove          - Remove member
```

### Statistics
```
/stats dashboard        - Statistics dashboard
/stats leaderboard      - Staff leaderboard
/stats member           - Member statistics
```

## 🔐 Security

- ✅ Full permission verification
- ✅ Cooldowns & Rate Limits
- ✅ SQL Injection protection
- ✅ Token protection in environment variables
- ✅ Comprehensive Audit Logs
- ✅ Blacklist & Whitelist

## 📊 Database

Supports:
- **SQLite** (default for development)
- **PostgreSQL** (for production)

All queries are async for better performance.

## 🌍 Supported Languages

- 🇸🇦 Arabic (default)
- 🇺🇸 English (coming soon)

## 📞 Support

- 📖 [Documentation](./docs)
- 🐛 [Report Issue](https://github.com/bsatmr3-dev/discord-tickets-bot/issues)
- 💬 [Request Feature](https://github.com/bsatmr3-dev/discord-tickets-bot/discussions)

## 📝 License

MIT License

## ✨ Contributors

- [@bsatmr3-dev](https://github.com/bsatmr3-dev) - Author

---

**Made with ❤️ for the Arabic Community**
