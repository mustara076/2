import os
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID", "12345"))
API_HASH = os.getenv("API_HASH", "your_api_hash")
BOT_TOKEN = os.getenv("BOT_TOKEN", "your_bot_token")
MONGO_DB_URI = os.getenv("MONGO_DB_URI", "your_mongodb_uri")
STRING_SESSION = os.getenv("STRING_SESSION", "your_string_session") # For Music
OWNER_ID = int(os.getenv("OWNER_ID", "12345678"))
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your_gemini_key")
OWNER_NAME = "Tera Master" # Apna naam yahan likhein