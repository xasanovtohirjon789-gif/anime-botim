import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN', 'YOUR_BOT_TOKEN_HERE')

# Bir nechta admin ID larni env dan olish
ADMIN_IDS = os.getenv('ADMIN_ID', '7614962801,7847223968,8591629462,5763542336').split(',')
ADMIN_IDS = [int(i.strip()) for i in ADMIN_IDS]

MANDATORY_CHANNELS = [
    {
  
    }
]

DATABASE_PATH = 'anime_bot.db'

MAX_MESSAGE_LENGTH = 40969

PARTS_PER_PAGE = 10

UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
