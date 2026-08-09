import sqlite3
import os
from datetime import datetime

DB_PATH = "data/bot.db"

def init_db():
    """Initialize the database"""
    os.makedirs("data", exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Users table for leveling
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            guild_id INTEGER NOT NULL,
            xp INTEGER DEFAULT 0,
            level INTEGER DEFAULT 1,
            last_xp_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            total_messages INTEGER DEFAULT 0,
            joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Guild settings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS guild_settings (
            guild_id INTEGER PRIMARY KEY,
            welcome_channel_id INTEGER,
            levelup_channel_id INTEGER,
            xp_multiplier REAL DEFAULT 1.0,
            welcome_enabled BOOLEAN DEFAULT 1,
            levelup_enabled BOOLEAN DEFAULT 1
        )
    ''')
    
    conn.commit()
    conn.close()

def get_user_data(user_id, guild_id):
    """Get user XP and level data"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('SELECT xp, level, total_messages FROM users WHERE user_id = ? AND guild_id = ?',
                   (user_id, guild_id))
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return {"xp": result[0], "level": result[1], "messages": result[2]}
    return None

def add_xp(user_id, guild_id, xp_amount):
    """Add XP to user and return level up info"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get current user data
    cursor.execute('SELECT xp, level FROM users WHERE user_id = ? AND guild_id = ?',
                   (user_id, guild_id))
    result = cursor.fetchone()
    
    if result:
        current_xp, current_level = result
        new_xp = current_xp + xp_amount
        new_level = calculate_level(new_xp)
        leveled_up = new_level > current_level
        
        cursor.execute('''
            UPDATE users SET xp = ?, level = ?, total_messages = total_messages + 1, last_xp_time = CURRENT_TIMESTAMP
            WHERE user_id = ? AND guild_id = ?
        ''', (new_xp, new_level, user_id, guild_id))
    else:
        # Create new user
        new_xp = xp_amount
        new_level = calculate_level(new_xp)
        leveled_up = new_level > 1
        
        cursor.execute('''
            INSERT INTO users (user_id, guild_id, xp, level, total_messages)
            VALUES (?, ?, ?, ?, 1)
        ''', (user_id, guild_id, new_xp, new_level))
    
    conn.commit()
    conn.close()
    
    return {"leveled_up": leveled_up, "new_level": new_level if result else 1}

def calculate_level(xp):
    """Calculate level based on XP (5 XP per level)"""
    return (xp // 5) + 1

def get_xp_for_level(level):
    """Get XP required to reach a level"""
    return (level - 1) * 5

def get_leaderboard(guild_id, limit=10):
    """Get top users by level and XP"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT user_id, level, xp FROM users
        WHERE guild_id = ?
        ORDER BY level DESC, xp DESC
        LIMIT ?
    ''', (guild_id, limit))
    
    results = cursor.fetchall()
    conn.close()
    
    return [(row[0], row[1], row[2]) for row in results]

def set_welcome_channel(guild_id, channel_id):
    """Set welcome channel for a guild"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT OR REPLACE INTO guild_settings (guild_id, welcome_channel_id)
        VALUES (?, ?)
    ''', (guild_id, channel_id))
    
    conn.commit()
    conn.close()

def get_welcome_channel(guild_id):
    """Get welcome channel for a guild"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('SELECT welcome_channel_id FROM guild_settings WHERE guild_id = ?',
                   (guild_id,))
    result = cursor.fetchone()
    conn.close()
    
    return result[0] if result else None
