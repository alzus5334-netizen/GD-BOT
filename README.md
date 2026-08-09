# GD-BOT - Discord Bot

A simple Discord bot built with discord.py.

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
   - Create a `.env` file in the root directory
   - Add your Discord bot token:
     ```
     DISCORD_TOKEN=your_bot_token_here
     ```

### Running the Bot

```bash
python bot.py
```

## Commands

- `!ping` - Check bot latency
- `!hello` - Get a greeting
- `!help` - Show available commands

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
3. Select permissions: `Send Messages`, `Read Messages`, `Embed Links`, etc.
4. Copy the generated URL and open it in your browser
5. Select your server and authorize

## Support

For issues or questions, open an issue on GitHub.
