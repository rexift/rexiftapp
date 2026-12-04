import discord
from discord import app_commands
from discord.ext import commands
import yt_dlp, os, uuid
from config import DOWNLOAD_DIR, MAX_FILE_SIZE

class Downloader(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def _download(self, interaction, url, fmt="best[filesize<20M]/best", audio=False):
        await interaction.response.defer(thinking=True)
        uid = uuid.uuid4().hex[:8]
        outtmpl = os.path.join(DOWNLOAD_DIR, f"{uid}_%(title).80s.%(ext)s")
        opts = {"outtmpl": outtmpl, "format": fmt, "quiet": True, "noplaylist": True}
        if audio:
            opts["postprocessors"] = [{"key": "FFmpegExtractAudio",
                                      "preferredcodec": "mp3", "preferredquality": "192"}]
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=True)
                fp = ydl.prepare_filename(info)
                if audio:
                    fp = os.path.splitext(fp)[0] + ".mp3"
            if os.path.getsize(fp) > MAX_FILE_SIZE:
                await interaction.followup.send("❌ File >25MB.")
                os.remove(fp); return
            await interaction.followup.send(
                content=f"✅ **{info.get('title','media')[:100]}**",
                file=discord.File(fp))
            os.remove(fp)
        except Exception as e:
            await interaction.followup.send(f"❌ `{str(e)[:200]}`")

    @app_commands.command(name="dl", description="Unduh video/foto dari link sosmed")
    async def dl(self, i, url: str): await self._download(i, url)

    @app_commands.command(name="mp3", description="Unduh audio mp3")
    async def mp3(self, i, url: str): await self._download(i, url, "bestaudio/best", True)

    @app_commands.command(name="mp4", description="Unduh video mp4 max 720p")
    async def mp4(self, i, url: str):
        await self._download(i, url, "best[height<=720][filesize<20M]/best[height<=720]")

    @app_commands.command(name="yt", description="Unduh dari YouTube")
    async def yt(self, i, url: str): await self._download(i, url)

    @app_commands.command(name="tt", description="Unduh dari TikTok")
    async def tt(self, i, url: str): await self._download(i, url)

    @app_commands.command(name="ig", description="Unduh dari Instagram")
    async def ig(self, i, url: str): await self._download(i, url)

    @app_commands.command(name="tw", description="Unduh dari Twitter/X")
    async def tw(self, i, url: str): await self._download(i, url)

    @app_commands.command(name="fb", description="Unduh dari Facebook")
    async def fb(self, i, url: str): await self._download(i, url)

    @app_commands.command(name="sc", description="Unduh dari SoundCloud")
    async def sc(self, i, url: str): await self._download(i, url, "bestaudio/best", True)

    @app_commands.command(name="twitch", description="Unduh clip Twitch")
    async def twitch(self, i, url: str): await self._download(i, url)

async def setup(bot):
    await bot.add_cog(Downloader(bot))