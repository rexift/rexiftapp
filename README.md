# MC Bot

Bot Discord bertema Minecraft + downloader media sosial dengan 100 slash command.

## Fitur

- 📥 **Downloader** — TikTok, Instagram, YouTube, Twitter/X, Facebook, SoundCloud, Twitch
- 🎮 **Minecraft** — status, players, skin, UUID, MOTD, versi, bedrock
- 💰 **Ekonomi** — daily, work, bank, transfer, leaderboard, rob, gamble
- 🎲 **Fun** — dice, coinflip, 8ball, RPS, meme, cat, dog
- 🛠️ **Utility** — ping, userinfo, serverinfo, avatar, banner, roleinfo
- 🔨 **Moderasi** — warn, kick, ban, mute, slowmode, clear
- 🎯 **Games** — slot, roulette, trivia, hangman, quiz
- ⚙️ **Admin** — poll, announce, autorole, reload, sync, backup

## Instalasi (Lokal)

```bash
git clone https://github.com/USERNAME/mcbot.git
cd mcbot
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# edit .env, isi DISCORD_TOKEN
python main.py
