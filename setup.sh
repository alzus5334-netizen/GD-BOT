#!/bin/bash

# GD-BOT Deployment Script for Your Own Server

echo "=== GD-BOT Setup ==="

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed. Please install it first."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "=== Setup Complete ==="
echo ""
echo "Next steps:"
echo "1. Edit .env and add your DISCORD_TOKEN"
echo "2. Run: source venv/bin/activate"
echo "3. Run: python bot.py"
echo ""
echo "To run bot in background with screen:"
echo "4. Run: screen -S discord-bot"
echo "5. Run: python bot.py"
echo "6. Press Ctrl+A then D to detach"
