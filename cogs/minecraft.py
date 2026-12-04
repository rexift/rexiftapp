import discord
from discord import app_commands
from discord.ext import commands
import mcstatus, aiohttp
from config import COLOR_MC

class Minecraft(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def _status(self, host):
        s = mcstatus.JavaServer.lookup(host)
        return await s.async_status()

    @app_commands.command(name="mcstatus", description="Status server MC")
    async def mcstatus(self, i, host: str):
        await i.response.defer()
        try:
            st = await self._status(host)
            e = discord.Embed(title=f"🎮 {host}", color=COLOR_MC)
            e.add_field(name="Online", value=f"{st.players.online}/{st.players.max}")
            e.add_field(name="Versi", value=st.version.name)
            e.add_field(name="Latensi", value=f"{st.latency:.0f}ms")
            e.add_field(name="MOTD", value=f"```{st.motd.to_plain()[:500]}```", inline=False)
            if st.icon: e.set_thumbnail(url=st.icon)
            await i.followup.send(embed=e)
        except Exception as e:
            await i.followup.send(f"❌ `{str(e)[:150]}`")

    @app_commands.command(name="mcplayers", description="Pemain online")
    async def mcplayers(self, i, host: str):
        await i.response.defer()
        try:
            st = await self._status(host)
            names = "\n".join(f"• {p.name}" for p in (st.players.sample or [])[:30]) or "Sample disabled"
            await i.followup.send(f"**{host}**:\n{names}")
        except Exception as e:
            await i.followup.send(f"❌ `{str(e)[:150]}`")

    @app_commands.command(name="mcskin", description="Skin pemain")
    async def mcskin(self, i, username: str):
        e = discord.Embed(title=f"🧑 {username}", color=COLOR_MC)
        e.set_image(url=f"https://mc-heads.net/body/{username}/300")
        await i.response.send_message(embed=e)

    @app_commands.command(name="mcmotd", description="MOTD server")
    async def mcmotd(self, i, host: str):
        await i.response.defer()
        try:
            st = await self._status(host)
            await i.followup.send(f"```{st.motd.to_plain()[:1800]}```")
        except Exception as e:
            await i.followup.send(f"❌ `{str(e)[:150]}`")

    @app_commands.command(name="mcversion", description="Versi server")
    async def mcversion(self, i, host: str):
        await i.response.defer()
        try:
            st = await self._status(host)
            await i.followup.send(f"📦 `{st.version.name}` (protocol {st.version.protocol})")
        except Exception as e:
            await i.followup.send(f"❌ `{str(e)[:150]}`")

    @app_commands.command(name="mcicon", description="Icon server")
    async def mcicon(self, i, host: str):
        await i.response.defer()
        try:
            st = await self._status(host)
            if st.icon:
                e = discord.Embed(title=f"Icon {host}", color=COLOR_MC)
                e.set_image(url=st.icon)
                await i.followup.send(embed=e)
            else:
                await i.followup.send("❌ Server tidak punya icon.")
        except Exception as e:
            await i.followup.send(f"❌ `{str(e)[:150]}`")

    @app_commands.command(name="mclatency", description="Cek ping server")
    async def mclatency(self, i, host: str):
        await i.response.defer()
        try:
            st = await self._status(host)
            await i.followup.send(f"📡 {host}: **{st.latency:.0f} ms**")
        except Exception as e:
            await i.followup.send(f"❌ `{str(e)[:150]}`")

    @app_commands.command(name="mccount", description="Jumlah pemain")
    async def mccount(self, i, host: str):
        await i.response.defer()
        try:
            st = await self._status(host)
            await i.followup.send(f"👥 {host}: **{st.players.online}/{st.players.max}**")
        except Exception as e:
            await i.followup.send(f"❌ `{str(e)[:150]}`")

    @app_commands.command(name="mcping", description="Ping cepat")
    async def mcping(self, i, host: str):
        await self.mclatency(i, host)

    @app_commands.command(name="mchost", description="Info host server")
    async def mchost(self, i, host: str):
        await self.mcstatus(i, host)

    @app_commands.command(name="mcbedrock", description="Status server Bedrock")
    async def mcbedrock(self, i, host: str):
        await i.response.defer()
        try:
            s = mcstatus.BedrockServer.lookup(host)
            st = await s.async_status()
            await i.followup.send(f"🟢 Bedrock {host}: {st.players.online}/{st.players.max} | {st.version.name}")
        except Exception as e:
            await i.followup.send(f"❌ `{str(e)[:150]}`")

    @app_commands.command(name="mchead", description="Kepala pemain MC")
    async def mchead(self, i, username: str):
        e = discord.Embed(title=username, color=COLOR_MC)
        e.set_image(url=f"https://mc-heads.net/head/{username}/200")
        await i.response.send_message(embed=e)

    @app_commands.command(name="mcavatar", description="Avatar pemain MC")
    async def mcavatar(self, i, username: str):
        e = discord.Embed(title=username, color=COLOR_MC)
        e.set_image(url=f"https://mc-heads.net/avatar/{username}/200")
        await i.response.send_message(embed=e)

    @app_commands.command(name="mcbody", description="Body pemain MC")
    async def mcbody(self, i, username: str):
        await self.mcskin(i, username)

    @app_commands.command(name="mcserverlist", description="Contoh server MC populer")
    async def mcserverlist(self, i):
        await i.response.send_message(
            "**Server populer:**\n"
            "• `play.hypixel.net`\n• `mc.hypixel.net`\n• `play.cubecraft.net`\n"
            "• `play.mineplex.com`\n• `mc.gamster.org`")

    @app_commands.command(name="mchelp", description="Bantuan perintah MC")
    async def mchelp(self, i):
        await i.response.send_message(
            "**Perintah MC:** /mcstatus /mcplayers /mcskin /mcmotd /mcversion "
            "/mcicon /mclatency /mccount /mcping /mchost /mcbedrock /mchead "
            "/mcavatar /mcbody /mcserverlist", ephemeral=True)

    @app_commands.command(name="mcuuid", description="Cek UUID pemain")
    async def mcuuid(self, i, username: str):
        async with aiohttp.ClientSession() as s:
            async with s.get(f"https://api.mojang.com/users/profiles/minecraft/{username}") as r:
                if r.status != 200:
                    await i.response.send_message(f"❌ `{username}` tidak ditemukan.")
                    return
                d = await r.json()
                await i.response.send_message(f"🆔 `{username}` → `{d['id']}`")

    @app_commands.command(name="mcprofile", description="Profil lengkap pemain")
    async def mcprofile(self, i, username: str):
        async with aiohttp.ClientSession() as s:
            async with s.get(f"https://api.mojang.com/users/profiles/minecraft/{username}") as r:
                if r.status != 200:
                    await i.response.send_message("❌ Tidak ditemukan.")
                    return
                d = await r.json()
                e = discord.Embed(title=f"Profil {username}", color=COLOR_MC)
                e.add_field(name="UUID", value=f"`{d['id']}`")
                e.set_image(url=f"https://mc-heads.net/body/{username}/300")
                await i.response.send_message(embed=e)

    @app_commands.command(name="mcrender", description="Render skin 3D")
    async def mcrender(self, i, username: str):
        e = discord.Embed(title=username, color=COLOR_MC)
        e.set_image(url=f"https://mc-heads.net/body/{username}/500")
        await i.response.send_message(embed=e)

    @app_commands.command(name="mcserverinfo", description="Info server MC lengkap")
    async def mcserverinfo(self, i, host: str):
        await self.mcstatus(i, host)

async def setup(bot):
    await bot.add_cog(Minecraft(bot))