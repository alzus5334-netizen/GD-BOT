import discord
from discord.ext import commands
from utils.database import add_xp, get_user_data

class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name='addxp')
    @commands.has_permissions(administrator=True)
    async def add_xp_cmd(self, ctx, member: discord.Member, xp: int):
        """Add XP to a member (admin only)"""
        if xp < 0:
            await ctx.send("❌ XP amount must be positive!")
            return
        
        add_xp(member.id, ctx.guild.id, xp)
        user_data = get_user_data(member.id, ctx.guild.id)
        
        embed = discord.Embed(
            title="✅ XP Added",
            description=f"Added {xp} XP to {member.mention}",
            color=discord.Color.green()
        )
        embed.add_field(name="New Level", value=f"Level {user_data['level']}", inline=True)
        embed.add_field(name="Total XP", value=f"{user_data['xp']}", inline=True)
        
        await ctx.send(embed=embed)
    
    @add_xp_cmd.error
    async def add_xp_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send("❌ You need administrator permissions to use this command.")
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.send("❌ Usage: `!addxp @member <xp_amount>`")
        elif isinstance(error, commands.BadArgument):
            await ctx.send("❌ Invalid member or XP amount.")

async def setup(bot):
    await bot.add_cog(Admin(bot))
