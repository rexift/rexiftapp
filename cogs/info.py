import discord
from discord import app_commands
from discord.ext import commands

class Info(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="help", description="Bantuan")
    async def help_cmd(self, i):
        e = discord.Embed(title="📖 Daftar Perintah", color=0x3498DB,
                          description="**Downloader:** /dl /mp3 /mp4 /yt /tt /ig /tw /fb /sc /twitch\n"
                                      "**Minecraft:** /mcstatus /mcplayers /mcskin ...\n"
                                      "**Economy:** /balance /daily /work /deposit /withdraw /transfer /leaderboard /rob /gamble\n"
                                      "**Fun:** /dice /coinflip /8ball /rps /joke /meme /cat /dog /quote /fact\n"
                                      "**Utility:** /ping /userinfo /serverinfo /avatar /banner /uptime /roleinfo /channelinfo /say /embed\n"
                                      "**Moderation:** /warn /warns /clearwarns /clear /kick /ban /unban /mute /unmute /slowmode\n"
                                      "**Info:** /help /about /invite /support /stats /botinfo /latency /shard /commands /changelog\n"
                                      "**Games:** /guess /trivia /hangman /tictactoe /connect4 /slot /roulette /blackjack /quiz /fasttype\n"
                                      "**Admin:** /prefix /welcome /autorole /setlog /poll /announce /setwelcome /reload /sync /backup")
        await i.response.send_message(embed=e, ephemeral=True)

    @app_commands.command(name="about", description="Tentang bot")
    async def about(self, i):
        e = discord.Embed(title="ℹ️ MC Bot", description="Bot Discord tema Minecraft + downloader.",
                          color=0x3498DB)
        e.add_field(name="Versi", value="1.0.0")
        e.add_field(name="Library", value="discord.py")
        await i.response.send_message(embed=e)

    @app_commands.command(name="invite", description="Link invite bot")
    async def invite(self, i):
        await i.response.send_message(
            f"https://discord.com/oauth2/authorize?client_id={self.bot.user.id}&scope=bot+applications.commands&permissions=8",
            ephemeral=True)

    @app_commands.command(name="support", description="Server support")
    async def support(self, i):
        await i.response.send_message("💬 Support: (isi link server Discord kamu)")

    @app_commands.command(name="stats", description="Statistik bot")
    async def stats(self, i):
        await i.response.send_message(
            f"📊 Server: {len(self.bot.guilds)} | User: {sum(g.member_count for g in self.bot.guilds)}")

    @app_commands.command(name="botinfo", description="Info bot")
    async def botinfo(self, i):
        await self.about(i)

    @app_commands.command(name="latency", description="Ping bot")
    async def latency(self, i):
        await i.response.send_message(f"🏓 {round(self.bot.latency*1000)}ms")

    @app_commands.command(name="shard", description="Info shard")
    async def shard(self, i):
        if self.bot.shards:
            sid, sh = next(iter(self.bot.shards.items()))
            await i.response.send_message(f"Shard {sid}: {len(sh.guilds)} server, latensi {round(sh.latency*1000)}ms")
        else:
            await i.response.send_message("Bot tidak sharding.")

    @app_commands.command(name="commands", description="Jumlah perintah")
    async def commands_cmd(self, i):
        await i.response.send_message(f"📜 {len(self.bot.tree.get_commands())} slash command.")

    @app_commands.command(name="changelog", description="Changelog bot")
    async def changelog(self, i):
        await i.response.send_message("📝 v1.0.0 — Rilis awal dengan 100 perintah.")

async def setup(bot):
    await bot.add_cog(Info(bot))