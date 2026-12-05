import discord
from discord import app_commands
from discord.ext import commands
import os
import uuid
import traceback

# --- Import yt-dlp dengan fallback yang jelas ---
try:
    import yt_dlp
    YTDLP_OK = True
    YTDLP_ERR = None
except Exception as e:
    YTDLP_OK = False
    YTDLP_ERR = str(e)

from config import DOWNLOAD_DIR, MAX_FILE_SIZE

# Pastikan folder download ada saat modul diimpor
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Cek ffmpeg sekali saat load (untuk /mp3 dan /sc)
import shutil
FFMPEG_OK = shutil.which("ffmpeg") is not None


class Downloader(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        if not YTDLP_OK:
            print(f"⚠️  yt-dlp gagal diimpor: {YTDLP_ERR}")
            print("   Jalankan: pip install -U yt-dlp")
        if not FFMPEG_OK:
            print("⚠️  ffmpeg tidak ditemukan. /mp3 dan /sc tidak akan berfungsi.")

    # ---------- Helper inti ----------
    async def _download(self, interaction: discord.Interaction, url: str,
                        fmt: str = "best[filesize<20M]/best", audio: bool = False):
        # 1. Cek dependensi
        if not YTDLP_OK:
            await interaction.response.send_message(
                "❌ Modul `yt-dlp` tidak terpasang. Jalankan `pip install -U yt-dlp` lalu restart bot.",
                ephemeral=True)
            return
        if audio and not FFMPEG_OK:
            await interaction.response.send_message(
                "❌ `ffmpeg` tidak ditemukan di server. Perintah audio tidak bisa dipakai.",
                ephemeral=True)
            return

        # 2. Validasi URL
        if not url.startswith(("http://", "https://")):
            await interaction.response.send_message(
                "❌ URL tidak valid (harus diawali http:// atau https://).", ephemeral=True)
            return

        # 3. Defer (harus dipanggil SEBELUM proses lama)
        try:
            await interaction.response.defer(thinking=True)
        except discord.InteractionResponded:
            pass

        uid = uuid.uuid4().hex[:8]
        outtmpl = os.path.join(DOWNLOAD_DIR, f"{uid}_%(title).80s.%(ext)s")

        ydl_opts = {
            "outtmpl": outtmpl,
            "format": fmt,
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "nocheckcertificate": True,
            "retries": 2,
            "socket_timeout": 20,
            "merge_output_format": "mp4",
            "restrictfilenames": True,
        }
        if audio:
            ydl_opts["postprocessors"] = [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }]

        filepath = None
        try:
            # 4. Eksekusi unduhan (blocking, jalankan di thread)
            import asyncio
            def _run():
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    return info, ydl.prepare_filename(info)

            info, filepath = await asyncio.to_thread(_run)

            # 5. Kalau audio, hasil akhirnya .mp3
            if audio:
                base = os.path.splitext(filepath)[0]
                if os.path.exists(base + ".mp3"):
                    filepath = base + ".mp3"

            # 6. Kalau karena merge ekstensi berubah
            if not os.path.exists(filepath):
                base = os.path.splitext(filepath)[0]
                for ext in (".mp4", ".webm", ".mkv", ".mp3", ".m4a", ".opus"):
                    if os.path.exists(base + ext):
                        filepath = base + ext
                        break

            # 7. Cek file benar-benar ada
            if not filepath or not os.path.exists(filepath):
                await interaction.followup.send(
                    "❌ Unduhan selesai tapi file tidak ditemukan. Coba link lain.")
                return

            # 8. Cek ukuran
            size = os.path.getsize(filepath)
            if size > MAX_FILE_SIZE:
                await interaction.followup.send(
                    f"❌ Ukuran file {size/1024/1024:.1f} MB melebihi batas "
                    f"{MAX_FILE_SIZE/1024/1024:.0f} MB Discord.")
                return

            # 9. Kirim
            title = (info.get("title") or "media")[:100]
            await interaction.followup.send(
                content=f"✅ **{title}** ({size/1024/1024:.2f} MB)",
                file=discord.File(filepath))

        except yt_dlp.utils.DownloadError as e:
            await interaction.followup.send(f"❌ Gagal unduh: `{str(e)[:300]}`")
        except discord.HTTPException as e:
            await interaction.followup.send(f"❌ Gagal kirim file ke Discord: `{str(e)[:200]}`")
        except Exception as e:
            traceback.print_exc()
            await interaction.followup.send(f"❌ Error: `{str(e)[:300]}`")
        finally:
            # 10. Selalu hapus file sementara
            if filepath and os.path.exists(filepath):
                try:
                    os.remove(filepath)
                except OSError:
                    pass

    # ---------- Perintah ----------
    @app_commands.command(name="dl", description="Unduh video/foto dari link sosmed")
    @app_commands.describe(url="Tautan media")
    async def dl(self, i: discord.Interaction, url: str):
        await self._download(i, url)

    @app_commands.command(name="mp3", description="Unduh audio mp3")
    @app_commands.describe(url="Tautan media")
    async def mp3(self, i: discord.Interaction, url: str):
        await self._download(i, url, "bestaudio/best", audio=True)

    @app_commands.command(name="mp4", description="Unduh video mp4 max 720p")
    @app_commands.describe(url="Tautan media")
    async def mp4(self, i: discord.Interaction, url: str):
        await self._download(i, url, "best[height<=720][filesize<20M]/best[height<=720]")

    @app_commands.command(name="yt", description="Unduh dari YouTube")
    @app_commands.describe(url="Tautan YouTube")
    async def yt(self, i: discord.Interaction, url: str):
        await self._download(i, url)

    @app_commands.command(name="tt", description="Unduh dari TikTok")
    @app_commands.describe(url="Tautan TikTok")
    async def tt(self, i: discord.Interaction, url: str):
        await self._download(i, url)

    @app_commands.command(name="ig", description="Unduh dari Instagram")
    @app_commands.describe(url="Tautan Instagram")
    async def ig(self, i: discord.Interaction, url: str):
        await self._download(i, url)

    @app_commands.command(name="tw", description="Unduh dari Twitter/X")
    @app_commands.describe(url="Tautan Twitter/X")
    async def tw(self, i: discord.Interaction, url: str):
        await self._download(i, url)

    @app_commands.command(name="fb", description="Unduh dari Facebook")
    @app_commands.describe(url="Tautan Facebook")
    async def fb(self, i: discord.Interaction, url: str):
        await self._download(i, url)

    @app_commands.command(name="sc", description="Unduh audio SoundCloud")
    @app_commands.describe(url="Tautan SoundCloud")
    async def sc(self, i: discord.Interaction, url: str):
        await self._download(i, url, "bestaudio/best", audio=True)

    @app_commands.command(name="twitch", description="Unduh clip Twitch")
    @app_commands.describe(url="Tautan clip Twitch")
    async def twitch(self, i: discord.Interaction, url: str):
        await self._download(i, url)


async def setup(bot: commands.Bot):
    await bot.add_cog(Downloader(bot))
