import discord, json, os, datetime
from discord import app_commands
from discord.ext import commands
from config import DATA_DIR

WARN_FILE = os.path.join(DATA_DIR, "warns.json")

def load_warns():
    if not os.path.exists(WARN_FILE): return {}
    with open(WARN_FILE, "r", encoding="utf-8") as f: return json.load(f)

def save_warns(d):
    with open(WARN_FILE, "w", encoding="utf-8") as f: json.dump(d, f, indent=2)

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="warn", description="Beri peringatan")
    @app_commands.checks.has_permissions(manage_messages=True)
    async def warn(self, i, user: discord.Member, alasan: str):
        d = load_warns(); d.setdefault(str(user.id), []).append(alasan); save_warns(d)
        await i.response.send_message(f"⚠️ {user.mention} diperingatkan: {alasan}")

    @app_commands.command(name="warns", description="Lihat peringatan user")
    async def warns(self, i, user: discord.Member):
        d = load_warns(); w = d.get(str(user.id), [])
        txt = "\n".join(f"{n+1}. {x}" for n, x in enumerate(w)) or "Tidak ada."
        await i.response.send_message(f"**Warn {user.display_name}:**\n{txt}")

    @app_commands.command(name="clearwarns", description="Hapus peringatan")
    @app_commands.checks.has_permissions(manage_messages=True)
    async def clearwarns(self, i, user: discord.Member):
        d = load_warns(); d.pop(str(user.id), None); save_warns(d)
        await i.response.send_message(f"✅ Warn {user.mention} dihapus.")

    @app_commands.command(name="clear", description="Hapus pesan")
    @app_commands.checks.has_permissions(manage_messages=True)
    async def clear(self, i, jumlah: int):
        await i.channel.purge(limit=jumlah+1)
        await i.response.send_message(f"🧹 {jumlah} pesan dihapus.", ephemeral=True)

    @app_commands.command(name="kick", description="Kick member")
    @app_commands.checks.has_permissions(kick_members=True)
    async def kick(self, i, user: discord.Member, alasan: str = "-"):
        await user.kick(reason=alasan)
        await i.response.send_message(f"👢 {user.mention} kicked: {alasan}")

    @app_commands.command(name="ban", description="Ban member")
    @app_commands.checks.has_permissions(ban_members=True)
    async def ban(self, i, user: discord.Member, alasan: str = "-"):
        await user.ban(reason=alasan)
        await i.response.send_message(f"🔨 {user.mention} banned: {alasan}")

    @app_commands.command(name="unban", description="Unban user")
    @app_commands.checks.has_permissions(ban_members=True)
    async def unban(self, i, user_id: str, alasan: str = "-"):
        u = await self.bot.fetch_user(int(user_id))
        await i.guild.unban(u, reason=alasan)
        await i.response.send_message(f"✅ {u} di-unban.")

    @app_commands.command(name="mute", description="Timeout member")
    @app_commands.checks.has_permissions(moderate_members=True)
    async def mute(self, i, user: discord.Member, menit: int, alasan: str = "-"):
        await user.timeout(datetime.timedelta(minutes=menit), reason=alasan)
        await i.response.send_message(f"🔇 {user.mention} dimute {menit}m.")

    @app_commands.command(name="unmute", description="Hapus timeout")
    @app_commands.checks.has_permissions(moderate_members=True)
    async def unmute(self, i, user: discord.Member):
        await user.timeout(None)
        await i.response.send_message(f"🔊 {user.mention} di-unmute.")

    @app_commands.command(name="slowmode", description="Set slowmode channel")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def slowmode(self, i, detik: int):
        await i.channel.edit(slowmode_delay=detik)
        await i.response.send_message(f"🐌 Slowmode: {detik}s")

async def setup(bot):
    await bot.add_cog(Moderation(bot))
