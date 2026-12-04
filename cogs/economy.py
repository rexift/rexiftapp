import discord, json, os, random, time
from discord import app_commands
from discord.ext import commands
from config import DATA_DIR

ECON_FILE = os.path.join(DATA_DIR, "economy.json")

def load_econ():
    if not os.path.exists(ECON_FILE): return {}
    with open(ECON_FILE, "r", encoding="utf-8") as f: return json.load(f)

def save_econ(d):
    with open(ECON_FILE, "w", encoding="utf-8") as f: json.dump(d, f, indent=2)

def get_user(d, uid):
    return d.setdefault(str(uid), {"wallet": 100, "bank": 0, "last_daily": 0, "last_work": 0})

class Economy(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="balance", description="Cek saldo")
    async def balance(self, i, user: discord.Member = None):
        user = user or i.user
        d = load_econ(); u = get_user(d, user.id); save_econ(d)
        await i.response.send_message(
            f"💰 **{user.display_name}**: Wallet `{u['wallet']}` | Bank `{u['bank']}`")

    @app_commands.command(name="daily", description="Klaim hadiah harian")
    async def daily(self, i):
        d = load_econ(); u = get_user(d, i.user.id)
        if time.time() - u["last_daily"] < 86400:
            sisa = int(86400 - (time.time() - u["last_daily"]))
            await i.response.send_message(f"⏳ Tunggu {sisa//3600}j {sisa%3600//60}m.")
            return
        u["wallet"] += 250; u["last_daily"] = time.time(); save_econ(d)
        await i.response.send_message("🎁 +250 coin!")

    @app_commands.command(name="work", description="Kerja dapat coin")
    async def work(self, i):
        d = load_econ(); u = get_user(d, i.user.id)
        if time.time() - u["last_work"] < 3600:
            sisa = int(3600 - (time.time() - u["last_work"]))
            await i.response.send_message(f"⏳ Tunggu {sisa//60}m.")
            return
        got = random.randint(50, 150)
        u["wallet"] += got; u["last_work"] = time.time(); save_econ(d)
        await i.response.send_message(f"💼 +{got} coin!")

    @app_commands.command(name="deposit", description="Setor ke bank")
    async def deposit(self, i, amount: int):
        d = load_econ(); u = get_user(d, i.user.id)
        if amount <= 0 or u["wallet"] < amount:
            await i.response.send_message("❌ Saldo tidak cukup."); return
        u["wallet"] -= amount; u["bank"] += amount; save_econ(d)
        await i.response.send_message(f"🏦 Setor {amount} coin.")

    @app_commands.command(name="withdraw", description="Tarik dari bank")
    async def withdraw(self, i, amount: int):
        d = load_econ(); u = get_user(d, i.user.id)
        if amount <= 0 or u["bank"] < amount:
            await i.response.send_message("❌ Saldo bank tidak cukup."); return
        u["bank"] -= amount; u["wallet"] += amount; save_econ(d)
        await i.response.send_message(f"💵 Tarik {amount} coin.")

    @app_commands.command(name="transfer", description="Transfer coin ke user lain")
    async def transfer(self, i, user: discord.Member, amount: int):
        if user.id == i.user.id or amount <= 0:
            await i.response.send_message("❌ Tidak valid."); return
        d = load_econ(); u = get_user(d, i.user.id)
        if u["wallet"] < amount:
            await i.response.send_message("❌ Saldo tidak cukup."); return
        u["wallet"] -= amount
        get_user(d, user.id)["wallet"] += amount
        save_econ(d)
        await i.response.send_message(f"💸 {i.user.mention} → {user.mention}: {amount} coin")

    @app_commands.command(name="leaderboard", description="Top 10 terkaya")
    async def leaderboard(self, i):
        d = load_econ()
        top = sorted(d.items(), key=lambda x: x[1].get("wallet",0)+x[1].get("bank",0), reverse=True)[:10]
        txt = "\n".join(f"{n+1}. <@{uid}> — {u.get('wallet',0)+u.get('bank',0)}"
                        for n, (uid, u) in enumerate(top))
        await i.response.send_message(f"🏆 **Top 10:**\n{txt or 'Kosong'}")

    @app_commands.command(name="rob", description="Rampok user (risiko)")
    async def rob(self, i, user: discord.Member):
        if user.id == i.user.id:
            await i.response.send_message("❌ Tidak bisa rampok diri sendiri."); return
        d = load_econ(); u = get_user(d, i.user.id); v = get_user(d, user.id)
        if v["wallet"] < 50:
            await i.response.send_message("❌ Target terlalu miskin."); return
        if random.random() < 0.4:
            loot = random.randint(20, min(200, v["wallet"]))
            v["wallet"] -= loot; u["wallet"] += loot
            save_econ(d)
            await i.response.send_message(f"✅ Berhasil rampok {loot} coin!")
        else:
            fine = random.randint(20, 100)
            u["wallet"] = max(0, u["wallet"] - fine)
            save_econ(d)
            await i.response.send_message(f"❌ Gagal! Denda {fine} coin.")

    @app_commands.command(name="gamble", description="Gamble coin")
    async def gamble(self, i, amount: int):
        d = load_econ(); u = get_user(d, i.user.id)
        if amount <= 0 or u["wallet"] < amount:
            await i.response.send_message("❌ Saldo tidak cukup."); return
        if random.random() < 0.45:
            u["wallet"] += amount; save_econ(d)
            await i.response.send_message(f"🎉 Menang {amount} coin!")
        else:
            u["wallet"] -= amount; save_econ(d)
            await i.response.send_message(f"💀 Kalah {amount} coin.")

async def setup(bot):
    await bot.add_cog(Economy(bot))