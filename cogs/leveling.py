import discord
from discord.ext import commands
import random
from utils.database import add_xp, get_user_data, calculate_level, get_xp_for_level
import time

class Leveling(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.cooldowns = {}  # Prevent XP spam
        self.xp_cooldown = 60  # 60 seconds between XP gains per user
    
    @commands.Cog.listener()
    async def on_message(self, message):
        """Award XP for messages"""
        if message.author.bot or not message.guild:
            return
        
        user_id = message.author.id
        guild_id = message.guild.id
        current_time = time.time()
        
        # Check cooldown
        cooldown_key = f"{user_id}_{guild_id}"
        if cooldown_key in self.cooldowns:
            if current_time - self.cooldowns[cooldown_key] < self.xp_cooldown:
                return
        
        # Award XP (random between 10-25)
        xp_gain = random.randint(10, 25)
        result = add_xp(user_id, guild_id, xp_gain)
        
        self.cooldowns[cooldown_key] = current_time
        
        # Check for level up
        if result["leveled_up"]:
            new_level = result["new_level"]
            embed = discord.Embed(
                title="🎉 Level Up!",
                description=f"{message.author.mention} reached **Level {new_level}**!",
                color=discord.Color.gold()
            )
            embed.set_thumbnail(url=message.author.avatar.url)
            embed.add_field(name="New Rank", value=f"Level {new_level}", inline=False)
            
            await message.channel.send(embed=embed)
    
    @commands.command(name='rank')
    async def rank(self, ctx, member: discord.Member = None):
        """Check your or another member's rank"""
        if member is None:
            member = ctx.author
        
        user_data = get_user_data(member.id, ctx.guild.id)
        
        if user_data is None:
            embed = discord.Embed(
                title="No Data",
                description=f"{member.mention} hasn't sent any messages yet!",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        level = user_data["level"]
        xp = user_data["xp"]
        messages = user_data["messages"]
        
        # Calculate XP for level up
        current_level_xp = get_xp_for_level(level)
        next_level_xp = get_xp_for_level(level + 1)
        xp_in_level = xp - current_level_xp
        xp_needed = next_level_xp - current_level_xp
        progress = (xp_in_level / xp_needed) * 100 if xp_needed > 0 else 100
        
        # Create progress bar
        bar_length = 20
        filled = int(bar_length * progress / 100)
        bar = "█" * filled + "░" * (bar_length - filled)
        
        embed = discord.Embed(
            title=f"📊 Rank - {member.name}",
            color=discord.Color.blue()
        )
        embed.set_thumbnail(url=member.avatar.url)
        embed.add_field(name="Level", value=f"**{level}**", inline=True)
        embed.add_field(name="Total XP", value=f"**{xp}**", inline=True)
        embed.add_field(name="Messages", value=f"**{messages}**", inline=True)
        embed.add_field(
            name="Progress to Next Level",
            value=f"{bar} {progress:.1f}%\n{xp_in_level}/{xp_needed} XP",
            inline=False
        )
        
        await ctx.send(embed=embed)
    
    @commands.command(name='leaderboard')
    async def leaderboard(self, ctx):
        """Show the server leaderboard"""
        from utils.database import get_leaderboard
        
        leaderboard_data = get_leaderboard(ctx.guild.id, limit=10)
        
        if not leaderboard_data:
            embed = discord.Embed(
                title="📈 Leaderboard",
                description="No users have earned XP yet!",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        description = ""
        for idx, (user_id, level, xp) in enumerate(leaderboard_data, 1):
            user = ctx.guild.get_member(user_id)
            if user:
                description += f"**{idx}.** {user.mention} - Level {level} ({xp} XP)\n"
            else:
                description += f"**{idx}.** <@{user_id}> - Level {level} ({xp} XP)\n"
        
        embed = discord.Embed(
            title="📈 Server Leaderboard",
            description=description,
            color=discord.Color.gold()
        )
        embed.set_footer(text=f"Top 10 members in {ctx.guild.name}")
        
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Leveling(bot))
