import discord
from discord.ext import commands
import asyncio
import time
from config import TOKEN

COGS = ["downloader", "minecraft", "economy", "fun",
        "utility", "moderation", "info", "games", "admin"]

class MCBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!", intents=intents)
        self.launch_time = time.time()

    async def setup_hook(self):
        for cog in COGS:
            await self.load_extension(f"cogs.{cog}")
        synced = await self.tree.sync()
        print(f"✅ {len(synced)} slash command tersinkron.")

    async def on_ready(self):
        print(f"🟢 Online sebagai {self.user}")
        await self.change_presence(activity=discord.Game(name="/help"))

async def main():
    if not TOKEN:
        raise RuntimeError("DISCORD_TOKEN belum diisi di .env")
    bot = MCBot()
    async with bot:
        await bot.start(TOKEN)

if __name__ == "__main__":
    asyncio.run(main())
