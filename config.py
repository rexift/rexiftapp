import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
MAX_FILE_SIZE = 25 * 1024 * 1024
DOWNLOAD_DIR = "downloads"
DATA_DIR = "data"

os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

COLOR_MC = 0x3CB371
COLOR_ERROR = 0xE74C3C
COLOR_INFO = 0x3498DB
COLOR_GOLD = 0xF1C40F