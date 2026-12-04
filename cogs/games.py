import discord, random
from discord import app_commands
from discord.ext import commands

class Games(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="guess", description="Tebak angka 1-100")
    async def guess(self, i, angka: int):
        if not hasattr(self, "guess_num"): self.guess_num = random.randint(1, 100)
        if angka == self.guess_num:
            await i.response.send_message(f"🎉 Benar! Angkanya {self.guess_num}.")
            del self.guess_num
        elif angka < self.guess_num:
            await i.response.send_message("📉 Terlalu kecil.")
        else:
            await i.response.send_message("📈 Terlalu besar.")

    @app_commands.command(name="trivia", description="Soal trivia")
    async def trivia(self, i):
        q = {"Berapa sisi dadu?": "6", "Warna langit cerah?": "biru",
             "Ibu kota Indonesia?": "jakarta"}
        soal, jawab = random.choice(list(q.items()))
        await i.response.send_message(f"❓ {soal}\n||Jawaban: {jawab}||")

    @app_commands.command(name="hangman", description="Mulai hangman")
    async def hangman(self, i):
        kata = random.choice(["creeper","steve","diamond","nether","ender"])
        await i.response.send_message(f"🎮 Hangman: `{'_'*len(kata)}` ({len(kata)} huruf)")

    @app_commands.command(name="tictactoe", description="Tic tac toe vs bot")
    async def ttt(self, i):
        await i.response.send_message("⭕❌ Tic Tac Toe: (fitur interaktif)")

    @app_commands.command(name="connect4", description="Connect 4 vs bot")
    async def c4(self, i):
        await i.response.send_message("🔴🟡 Connect 4: (fitur interaktif)")

    @app_commands.command(name="slot", description="Mesin slot")
    async def slot(self, i):
        emoji = ["🍒","🍋","🍇","⭐","💎"]
        r = [random.choice(emoji) for _ in range(3)]
        menang = len(set(r)) == 1
        await i.response.send_message(f"🎰 {' | '.join(r)}\n{'🎉 JACKPOT!' if menang else 'Coba lagi!'}")

    @app_commands.command(name="roulette", description="Roulette")
    async def roulette(self, i):
        n = random.randint(0, 36)
        warna = "merah" if n % 2 else "hitam"
        await i.response.send_message(f"🎡 Bola: **{n}** ({warna})")

    @app_commands.command(name="blackjack", description="Blackjack vs bot")
    async def blackjack(self, i):
        await i.response.send_message("🃏 Blackjack: (fitur interaktif)")

    @app_commands.command(name="quiz", description="Kuis Minecraft")
    async def quiz(self, i):
        qs = [("Berapa lapis armor diamond?", "4"), ("Mob yang takut air?", "enderman"),
              ("Dimensi neraka?", "nether")]
        q, a = random.choice(qs)
        await i.response.send_message(f"❓ {q}\n||{a}||")

    @app_commands.command(name="fasttype", description="Tes kecepatan mengetik")
    async def fasttype(self, i):
        kata = random.choice(["minecraft","creeper","diamond","netherite","enderman"])
        await i.response.send_message(f"⌨️ Ketik secepat mungkin: **{kata}**")

async def setup(bot):
    await bot.add_cog(Games(bot))