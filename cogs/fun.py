import discord, random, aiohttp
from discord import app_commands
from discord.ext import commands

class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="dice", description="Lempar dadu")
    async def dice(self, i, sisi: int = 6):
        await i.response.send_message(f"🎲 Dapat **{random.randint(1, sisi)}** (d{sisi})")

    @app_commands.command(name="coinflip", description="Lempar koin")
    async def coinflip(self, i):
        await i.response.send_message(f"🪙 **{random.choice(['Angka','Gambar'])}**")

    @app_commands.command(name="8ball", description="Tanya bola 8")
    async def eightball(self, i, pertanyaan: str):
        jawab = ["Ya","Tidak","Mungkin","Tentu","Jangan harap","Coba lagi","Pasti","Tidak yakin"]
        await i.response.send_message(f"🎱 {pertanyaan}\n→ **{random.choice(jawab)}**")

    @app_commands.command(name="rps", description="Batu gunting kertas")
    @app_commands.choices(pilihan=[
        app_commands.Choice(name="Batu", value="batu"),
        app_commands.Choice(name="Gunting", value="gunting"),
        app_commands.Choice(name="Kertas", value="kertas")])
    async def rps(self, i, pilihan: app_commands.Choice[str]):
        bot = random.choice(["batu","gunting","kertas"])
        p = pilihan.value
        if p == bot: hasil = "Seri!"
        elif (p=="batu" and bot=="gunting") or (p=="gunting" and bot=="kertas") or (p=="kertas" and bot=="batu"):
            hasil = "Kamu menang!"
        else: hasil = "Kamu kalah!"
        await i.response.send_message(f"Kamu: {p} | Bot: {bot} → **{hasil}**")

    @app_commands.command(name="joke", description="Lelucon")
    async def joke(self, i):
        jokes = ["Kenapa Minecraft? Karena blok.", "Creeper datang: sssss... BOOM!",
                 "Steve tidak pernah tidur. Ia hanya menunggu.", "Why did chicken cross road? To find diamonds."]
        await i.response.send_message(f"😂 {random.choice(jokes)}")

    @app_commands.command(name="meme", description="Meme acak")
    async def meme(self, i):
        async with aiohttp.ClientSession() as s:
            async with s.get("https://meme-api.com/gimme") as r:
                if r.status != 200:
                    await i.response.send_message("❌ Gagal ambil meme."); return
                d = await r.json()
                e = discord.Embed(title=d["title"], color=0xF1C40F)
                e.set_image(url=d["url"])
                await i.response.send_message(embed=e)

    @app_commands.command(name="cat", description="Foto kucing")
    async def cat(self, i):
        async with aiohttp.ClientSession() as s:
            async with s.get("https://api.thecatapi.com/v1/images/search") as r:
                d = await r.json()
                e = discord.Embed(color=0xF1C40F); e.set_image(url=d[0]["url"])
                await i.response.send_message(embed=e)

    @app_commands.command(name="dog", description="Foto anjing")
    async def dog(self, i):
        async with aiohttp.ClientSession() as s:
            async with s.get("https://dog.ceo/api/breeds/image/random") as r:
                d = await r.json()
                e = discord.Embed(color=0xF1C40F); e.set_image(url=d["message"])
                await i.response.send_message(embed=e)

    @app_commands.command(name="quote", description="Kutipan motivasi")
    async def quote(self, i):
        quotes = ["Jangan menyerah, diamond ada di bawah.",
                  "Setiap blok adalah awal cerita.",
                  "Creeper pun bisa jadi teman.",
                  "Bersabar, Nether butuh waktu."]
        await i.response.send_message(f"💬 *{random.choice(quotes)}*")

    @app_commands.command(name="fact", description="Fakta Minecraft")
    async def fact(self, i):
        facts = ["Enderman takut air.", "Nether 1:8 dengan Overworld.",
                 "Piglin bisa dijinakkan dengan emas.", "Warden buta tapi peka suara."]
        await i.response.send_message(f"🧠 {random.choice(facts)}")

async def setup(bot):
    await bot.add_cog(Fun(bot))