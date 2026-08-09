import discord
from discord.ext import commands
from utils.database import get_welcome_channel, set_welcome_channel
import time

class Welcomer(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Welcome new members to the server"""
        welcome_channel_id = get_welcome_channel(member.guild.id)
        
        if welcome_channel_id:
            channel = self.bot.get_channel(welcome_channel_id)
            if channel:
                embed = discord.Embed(
                    title=f"Welcome to {member.guild.name}!",
                    description=f"Welcome {member.mention}! 👋\n\nWe're excited to have you here. Check out the rules and enjoy your stay!",
                    color=discord.Color.green(),
                    timestamp=discord.utils.utcnow()
                )
                embed.set_thumbnail(url=member.avatar.url)
                embed.add_field(name="Member Count", value=f"You are member #{member.guild.member_count}", inline=False)
                embed.set_footer(text=f"Welcome • {member.guild.name}")
                
                await channel.send(embed=embed)
    
    @commands.Cog.listener()
    async def on_member_remove(self, member):
        """Send goodbye message when member leaves"""
        welcome_channel_id = get_welcome_channel(member.guild.id)
        
        if welcome_channel_id:
            channel = self.bot.get_channel(welcome_channel_id)
            if channel:
                embed = discord.Embed(
                    title="Member Left",
                    description=f"{member.mention} has left the server. 👋",
                    color=discord.Color.red(),
                    timestamp=discord.utils.utcnow()
                )
                embed.set_thumbnail(url=member.avatar.url)
                
                await channel.send(embed=embed)
    
    @commands.command(name='setwelcome')
    @commands.has_permissions(administrator=True)
    async def set_welcome(self, ctx, channel: discord.TextChannel = None):
        """Set the welcome channel (admin only)"""
        if channel is None:
            channel = ctx.channel
        
        set_welcome_channel(ctx.guild.id, channel.id)
        
        embed = discord.Embed(
            title="✅ Welcome Channel Set",
            description=f"Welcome messages will now be sent to {channel.mention}",
            color=discord.Color.green()
        )
        await ctx.send(embed=embed)
    
    @set_welcome.error
    async def set_welcome_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send("❌ You need administrator permissions to use this command.")

async def setup(bot):
    await bot.add_cog(Welcomer(bot))
