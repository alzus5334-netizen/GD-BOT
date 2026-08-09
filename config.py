# Bot Configuration
import os
from dotenv import load_dotenv

load_dotenv()

# Discord Bot Token
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

# Command prefix
COMMAND_PREFIX = "!"

# Bot activity/status
BOT_ACTIVITY = "!help for commands"
BOT_STATUS = "online"  # online, idle, dnd, invisible

# Database
DB_PATH = "data/bot.db"

# XP Settings
XP_COOLDOWN = 60  # seconds between XP gains
XP_MIN = 10  # minimum XP per message
XP_MAX = 25  # maximum XP per message

# Leveling
XP_PER_LEVEL = 5
