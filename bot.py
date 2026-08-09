import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import asyncio
from utils.database import init_db
from config import DISCORD_TOKEN, COMMAND_PREFIX, BOT_ACTIVITY

# Load environment variables
load_dotenv()

# Initialize database
init_db()

# Create bot with command prefix and intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=COMMAND_PREFIX, intents=intents)

@bot.event
async def on_ready():
    """Bot startup event"""
    print(f'{bot.user} has connected to Discord!')
    print('------')
    print(f'Logged in as: {bot.user.name}#{bot.user.discriminator}')
    print(f'User ID: {bot.user.id}')
    print('------')
    
    # Set bot activity
    await bot.change_presence(activity=discord.Game(name=BOT_ACTIVITY))

@bot.command(name='ping')
async def ping(ctx):
    """Responds with bot latency"""
    await ctx.send(f'Pong! {round(bot.latency * 1000)}ms')

@bot.command(name='hello')
async def hello(ctx):
    """Greets the user"""
    await ctx.send(f'Hello {ctx.author.name}!')

@bot.command(name='help')
async def help_command(ctx):
    """Shows available commands"""
    embed = discord.Embed(
        title="📚 Help - Available Commands",
        color=discord.Color.blue(),
        description="Here are all available commands:"
    )
    
    # General commands
    embed.add_field(
        name="🎮 General",
        value="`!ping` - Check bot latency\n`!hello` - Get a greeting\n`!help` - Show this message",
        inline=False
    )
    
    # Leveling commands
    embed.add_field(
        name="📊 Leveling",
        value="`!rank [@member]` - Check rank and XP\n`!leaderboard` - View top 10 members",
        inline=False
    )
    
    # Admin commands
    embed.add_field(
        name="⚙️ Admin (Administrator Only)",
        value="`!setwelcome [#channel]` - Set welcome channel\n`!addxp @member <amount>` - Add XP to member",
        inline=False
    )
    
    embed.set_footer(text="Earn XP by chatting! Level up and climb the ranks.")
    await ctx.send(embed=embed)

async def load_cogs():
    """Load all cogs from the cogs directory"""
    cogs_dir = "cogs"
    if not os.path.exists(cogs_dir):
        os.makedirs(cogs_dir)
    
    for filename in os.listdir(cogs_dir):
        if filename.endswith(".py"):
            cog_name = filename[:-3]
            try:
                await bot.load_extension(f"cogs.{cog_name}")
                print(f"✓ Loaded cog: {cog_name}")
            except Exception as e:
                print(f"✗ Failed to load cog {cog_name}: {e}")

async def main():
    """Main startup function"""
    async with bot:
        await load_cogs()
        await bot.start(DISCORD_TOKEN)

# Run the bot
if __name__ == "__main__":
    if not DISCORD_TOKEN:
        print("ERROR: DISCORD_TOKEN not found in .env file")
    else:
        asyncio.run(main())
