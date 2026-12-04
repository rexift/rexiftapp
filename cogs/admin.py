import discord, io, json, os
from discord import app_commands
from discord.ext import commands
from config import DATA_DIR

class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="prefix", description="Lihat prefix")
    async def prefix(self, i):
        await i.response.send_message("Prefix: `!` (slash command lebih disarankan)")

    @app_commands.command(name="welcome", description="Set pesan welcome")
    @app_commands.checks.has_permissions(manage_guild=True)
    async def welcome(self, i, pesan: str):
        await i.response.send_message(f"✅ Welcome diset: {pesan}")

    @app_commands.command(name="autorole", description="Set autorole")
    @app_commands.checks.has_permissions(manage_guild=True)
    async def autorole(self, i, role: discord.Role):
        await i.response.send_message(f"✅ Autorole: {role.mention}")

    @app_commands.command(name="setlog", description="Set channel log")
    @app_commands.checks.has_permissions(manage_guild=True)
    async def setlog(self, i, channel: discord.TextChannel):
        await i.response.send_message(f"✅ Log channel: {channel.mention}")

    @app_commands.command(name="poll", description="Buat polling")
    async def poll(self, i, pertanyaan: str, opsi1: str, opsi2: str):
        e = discord.Embed(title=f"📊 {pertanyaan}", color=0x3498DB)
        e.add_field(name="Opsi 1", value=opsi1)
        e.add_field(name="Opsi 2", value=opsi2)
        await i.response.send_message(embed=e)
        m = await i.original_response()
        await m.add_reaction("1️⃣"); await m.add_reaction("2️⃣")

    @app_commands.command(name="announce", description="Pengumuman")
    @app_commands.checks.has_permissions(manage_guild=True)
    async def announce(self, i, channel: discord.TextChannel, pesan: str):
        e = discord.Embed(title="📢 Pengumuman", description=pesan, color=0xF1C40F)
        await channel.send(embed=e)
        await i.response.send_message("✅ Terkirim.", ephemeral=True)

    @app_commands.command(name="setwelcome", description="Set channel welcome")
    @app_commands.checks.has_permissions(manage_guild=True)
    async def setwelcome(self, i, channel: discord.TextChannel):
        await i.response.send_message(f"✅ Welcome channel: {channel.mention}")

    @app_commands.command(name="reload", description="Reload cog")
    @app_commands.checks.has_permissions(administrator=True)
    async def reload(self, i, cog: str):
        try:
            await self.bot.reload_extension(f"cogs.{cog}")
            await i.response.send_message(f"✅ Reloaded `{cog}`")
        except Exception as e:
            await i.response.send_message(f"❌ `{e}`")

    @app_commands.command(name="sync", description="Sync slash commands")
    @app_commands.checks.has_permissions(administrator=True)
    async def sync(self, i):
        synced = await self.bot.tree.sync()
        await i.response.send_message(f"✅ {len(synced)} command disync.")

    @app_commands.command(name="backup", description="Backup data JSON")
    @app_commands.checks.has_permissions(administrator=True)
    async def backup(self, i):
        files = {}
        for f in os.listdir(DATA_DIR):
            if f.endswith(".json"):
                with open(os.path.join(DATA_DIR, f), "r") as fp:
                    files[f] = fp.read()
        buf = io.BytesIO(json.dumps(files, indent=2).encode())
        await i.response.send_message("📦 Backup:", file=discord.File(buf, "backup.json"))

async def setup(bot):
    await bot.add_cog(Admin(bot))