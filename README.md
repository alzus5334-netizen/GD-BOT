# GD-BOT - Discord Bot with Leveling System

A Discord bot built with discord.py featuring a **leveling system**, **welcome messages**, **rank tracking**, and more!

## Features

✨ **Core Features:**
- 🎯 **XP & Leveling System** - Earn XP by chatting, level up and climb the ranks
- 👋 **Welcome Messages** - Automated welcome messages for new members
- 📊 **Rank Checking** - Check your level, XP, and progress
- 📈 **Leaderboard** - Compete with others on the server leaderboard
- ⚙️ **Admin Commands** - Add XP, configure welcome channel
- 💾 **SQLite Database** - Persistent data storage

## Getting Started

### Prerequisites
- Python 3.8 or higher
- A Discord bot token (from [Discord Developer Portal](https://discord.com/developers/applications))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/alzus5334-netizen/GD-BOT.git
   cd GD-BOT
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Copy `.env.example` to `.env`
   - Add your Discord bot token:
     ```
     DISCORD_TOKEN=your_bot_token_here
     ```

### Running the Bot

```bash
python bot.py
```

## Commands

### General Commands
- `!ping` - Check bot latency
- `!hello` - Get a greeting
- `!help` - Show all available commands

### Leveling Commands
- `!rank [@member]` - Check your or another member's rank and XP progress
- `!leaderboard` - View the top 10 members by level and XP

### Admin Commands (Administrator Only)
- `!setwelcome [#channel]` - Set the welcome channel (defaults to current channel)
- `!addxp @member <amount>` - Add XP to a specific member

## How XP Works

- **XP Gain**: Send messages to earn XP (10-25 per message)
- **Cooldown**: XP gained once per minute per user (prevents spam)
- **Levels**: Every 5 XP = 1 level increase
- **Level Up**: Automatic notification when you reach a new level

## Project Structure

```
GD-BOT/
├── bot.py                  # Main bot entry point
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── cogs/                   # Command modules
│   ├── leveling.py         # XP and leveling system
│   ├── welcomer.py         # Welcome messages
│   └── admin.py            # Admin commands
├── utils/
│   └── database.py         # SQLite database functions
└── data/
    └── bot.db             # SQLite database (auto-created)
```

## Cogs Explained

### Leveling Cog (`cogs/leveling.py`)
- Awards XP for messages
- Tracks level progression
- Announces level ups
- Provides `!rank` and `!leaderboard` commands

### Welcomer Cog (`cogs/welcomer.py`)
- Sends welcome embeds for new members
- Sends goodbye messages when members leave
- Configurable welcome channel with `!setwelcome`

### Admin Cog (`cogs/admin.py`)
- Admin-only commands for managing XP
- Add XP to specific members

## Database Schema

### Users Table
- `user_id`: Discord user ID
- `guild_id`: Discord server ID
- `xp`: Total experience points
- `level`: Current level
- `total_messages`: Messages sent
- `last_xp_time`: Timestamp of last XP gain
- `joined_at`: When user first gained XP

### Guild Settings Table
- `guild_id`: Discord server ID
- `welcome_channel_id`: Welcome message channel
- `xp_multiplier`: XP multiplier for the server
- `welcome_enabled`: Toggle welcome messages

## Deployment

### Option 1: Replit (Easiest)
1. Go to [Replit](https://replit.com)
2. Import from GitHub
3. Add `.env` with your bot token
4. Click Run

### Option 2: Railway.app
1. Connect your GitHub repo
2. Add `DISCORD_TOKEN` environment variable
3. Auto-deploys on push

### Option 3: Your Own Server
```bash
# Using screen (terminal multiplexer)
screen -S discord-bot
python bot.py

# Detach: Ctrl+A then D
# Reattach: screen -r discord-bot
```

## Getting Your Bot Token

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application"
3. Go to "Bot" section and click "Add Bot"
4. Under "TOKEN", click "Copy"
5. Paste into `.env` file as `DISCORD_TOKEN=<token>`

## Inviting the Bot to Your Server

1. In Developer Portal, go to "OAuth2" → "URL Generator"
2. Select scopes: `bot`
3. Select permissions:
   - Send Messages
   - Embed Links
   - Read Message History
   - Manage Messages
4. Copy the generated URL and open it in your browser
5. Select your server and authorize

## Configuration

Edit `config.py` to customize:
- `COMMAND_PREFIX` - Change command prefix (default: `!`)
- `XP_COOLDOWN` - Seconds between XP gains (default: 60)
- `XP_MIN` / `XP_MAX` - XP range per message
- `BOT_ACTIVITY` - Bot status message

## Troubleshooting

### Bot doesn't respond to commands
- Check that bot has permissions in the channel
- Verify bot role is higher than roles you're trying to manage
- Ensure `message_content` intent is enabled in Developer Portal

### Database errors
- Delete the `data/bot.db` file to reset database
- Check file permissions in the `data/` directory

### XP not increasing
- Check cooldown (1 minute between XP gains)
- Verify bot is listening to `on_message` event

## Support

For issues or questions, open an issue on GitHub: [GD-BOT Issues](https://github.com/alzus5334-netizen/GD-BOT/issues)

## License

This project is open source and available under the MIT License.

## Contributors

- [alzus5334-netizen](https://github.com/alzus5334-netizen)
