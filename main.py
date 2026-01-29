import os
from pyrogram import Client, filters
from pytgcalls import PyTgCalls
from pytgcalls.types import AudioPiped
from flask import Flask
from threading import Thread

# Config (Variables Render settings se uthayega)
API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN")
SESSION = os.environ.get("SESSION")

app = Client("MusicBot", API_ID, API_HASH, bot_token=BOT_TOKEN)
assistant = Client("Assistant", API_ID, API_HASH, session_string=SESSION)
call_py = PyTgCalls(assistant)

# Web Server for 24/7
web = Flask('')
@web.route('/')
def home(): return "Bot is Alive!"

@app.on_message(filters.command("play") & filters.group)
async def play(client, message):
    if not message.reply_to_message or not message.reply_to_message.audio:
        return await message.reply("Kisi audio file ko reply karke command do! 🎵")
    
    m = await message.reply("Downloading and Joining... ⏳")
    path = await message.reply_to_message.download()
    
    try:
        await call_py.join_group_call(message.chat.id, AudioPiped(path))
        await m.edit(f"🎶 **Playing:** `{message.reply_to_message.audio.file_name}`")
    except Exception as e:
        await m.edit(f"Error: {e}")

@app.on_message(filters.command("stop") & filters.group)
async def stop(client, message):
    try:
        await call_py.leave_group_call(message.chat.id)
        await message.reply("Stopped! 👋")
    except: pass

if __name__ == "__main__":
    Thread(target=lambda: web.run(host='0.0.0.0', port=8080)).start()
    app.start()
    assistant.start()
    call_py.start()
    print("Bot Started!")
    app.run()
