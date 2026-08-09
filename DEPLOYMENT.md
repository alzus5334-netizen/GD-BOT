# GD-BOT Server Deployment Guide

## Prerequisites
- Linux server (Ubuntu, Debian, CentOS, etc.)
- SSH access to your server
- Python 3.8+ installed
- Your Discord bot token

## Step 1: Connect to Your Server
```bash
ssh user@your_server_ip
```

## Step 2: Clone the Repository
```bash
cd ~
git clone https://github.com/alzus5334-netizen/GD-BOT.git
cd GD-BOT
```

## Step 3: Run Setup Script
```bash
chmod +x setup.sh
./setup.sh
```

This will:
- Create a Python virtual environment
- Install dependencies from requirements.txt
- Show you next steps

## Step 4: Add Your Bot Token
```bash
nano .env
```
Replace `your_bot_token_here` with your actual Discord bot token, then save (Ctrl+X, Y, Enter).

## Step 5: Test the Bot
```bash
source venv/bin/activate
python bot.py
```

If the bot connects successfully, press `Ctrl+C` to stop it.

---

## Option A: Run Bot in Background with Screen (Simple)

### Start Bot in Screen Session
```bash
screen -S discord-bot
source venv/bin/activate
python bot.py
```

### Detach from Screen
Press `Ctrl+A` then `D` (bot keeps running)

### Reattach to Screen
```bash
screen -r discord-bot
```

### View Bot Logs
```bash
screen -r discord-bot
```

### Stop Bot
```bash
screen -r discord-bot
# Press Ctrl+C
exit
```

---

## Option B: Run Bot with Systemd (Recommended for 24/7)

### 1. Create a System User
```bash
sudo useradd -m -s /bin/bash gdbot
sudo chown -R gdbot:gdbot /home/gdbot/GD-BOT
```

### 2. Copy Service File
```bash
sudo cp gdbot.service /etc/systemd/system/
sudo systemctl daemon-reload
```

### 3. Start the Bot Service
```bash
sudo systemctl start gdbot
sudo systemctl enable gdbot  # Auto-start on reboot
```

### 4. Check Status
```bash
sudo systemctl status gdbot
```

### 5. View Logs
```bash
sudo journalctl -u gdbot -f  # Follow logs in real-time
```

### 6. Stop Bot
```bash
sudo systemctl stop gdbot
```

### 7. Restart Bot
```bash
sudo systemctl restart gdbot
```

---

## Option C: Run with PM2 (Node.js-style Process Manager)

### Install PM2
```bash
sudo npm install -g pm2
```

### Start Bot with PM2
```bash
cd /home/gdbot/GD-BOT
source venv/bin/activate
pm2 start bot.py --name "discord-bot"
pm2 save
pm2 startup
```

### Check Status
```bash
pm2 status
```

### View Logs
```bash
pm2 logs discord-bot
```

---

## Troubleshooting

### Bot Won't Connect
- Check your `.env` file has the correct token
- Verify the bot is invited to your Discord server
- Check Discord Developer Portal for any errors

### Permission Denied Error
```bash
chmod +x setup.sh
```

### Python Not Found
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

### Check Bot is Running
```bash
ps aux | grep python
```

---

## Keeping Your Bot Updated
```bash
cd GD-BOT
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart gdbot  # If using systemd
```

---

## Security Tips
1. **Never commit your `.env` file** (it's in `.gitignore`)
2. **Use a strong bot token** - regenerate if compromised
3. **Run bot as non-root user** (not as root)
4. **Use firewall** if needed: `sudo ufw allow ssh`
5. **Update server regularly**: `sudo apt update && sudo apt upgrade`
