import discord, time
from discord import app_commands
from discord.ext import commands

class Utility(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="ping", description="Latensi bot")
    async def ping(self, i):
        await i.response.send_message(f"🏓 Pong! {round(self.bot.latency*1000)}ms")

    @app_commands.command(name="userinfo", description="Info user")
    async def userinfo(self, i, user: discord.Member = None):
        user = user or i.user
        e = discord.Embed(title=str(user), color=0x3498DB)
        e.set_thumbnail(url=user.display_avatar.url)
        e.add_field(name="ID", value=user.id)
        e.add_field(name="Dibuat", value=user.created_at.strftime("%Y-%m-%d"))
        e.add_field(name="Join", value=user.joined_at.strftime("%Y-%m-%d") if user.joined_at else "-")
        await i.response.send_message(embed=e)

    @app_commands.command(name="serverinfo", description="Info server")
    async def serverinfo(self, i):
        g = i.guild
        e = discord.Embed(title=g.name, color=0x3498DB)
        e.add_field(name="Owner", value=g.owner.mention if g.owner else "-")
        e.add_field(name="Member", value=g.member_count)
        e.add_field(name="Channel", value=len(g.channels))
        e.add_field(name="Role", value=len(g.roles))
        e.add_field(name="Dibuat", value=g.created_at.strftime("%Y-%m-%d"))
        if g.icon: e.set_thumbnail(url=g.icon.url)
        await i.response.send_message(embed=e)

    @app_commands.command(name="avatar", description="Avatar user")
    async def avatar(self, i, user: discord.Member = None):
        user = user or i.user
        e = discord.Embed(color=0x3498DB)
        e.set_image(url=user.display_avatar.url)
        await i.response.send_message(embed=e)

    @app_commands.command(name="banner", description="Banner user")
    async def banner(self, i, user: discord.Member = None):
        user = user or i.user
        u = await self.bot.fetch_user(user.id)
        if not u.banner:
            await i.response.send_message("❌ User tidak punya banner."); return
        e = discord.Embed(color=0x3498DB); e.set_image(url=u.banner.url)
        await i.response.send_message(embed=e)

    @app_commands.command(name="uptime", description="Uptime bot")
    async def uptime(self, i):
        sec = int(time.time() - self.bot.launch_time)
        await i.response.send_message(f"⏱️ {sec//3600}j {sec%3600//60}m {sec%60}d")

    @app_commands.command(name="roleinfo", description="Info role")
    async def roleinfo(self, i, role: discord.Role):
        e = discord.Embed(title=role.name, color=role.color)
        e.add_field(name="ID", value=role.id)
        e.add_field(name="Member", value=len(role.members))
        e.add_field(name="Posisi", value=role.position)
        await i.response.send_message(embed=e)

    @app_commands.command(name="channelinfo", description="Info channel")
    async def channelinfo(self, i, channel: discord.TextChannel = None):
        ch = channel or i.channel
        e = discord.Embed(title=ch.name, color=0x3498DB)
        e.add_field(name="ID", value=ch.id)
        e.add_field(name="Topik", value=ch.topic or "-")
        e.add_field(name="Dibuat", value=ch.created_at.strftime("%Y-%m-%d"))
        await i.response.send_message(embed=e)

    @app_commands.command(name="say", description="Bot kirim pesan")
    async def say(self, i, pesan: str):
        await i.response.send_message(pesan)

    @app_commands.command(name="embed", description="Bot kirim embed")
    async def embed_cmd(self, i, judul: str, isi: str):
        e = discord.Embed(title=judul, description=isi, color=0x3498DB)
        await i.response.send_message(embed=e)

async def setup(bot):
    await bot.add_cog(Utility(bot))