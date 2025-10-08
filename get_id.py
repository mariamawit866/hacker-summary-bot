# get_chat_id.py
import os
from dotenv import load_dotenv
from telegram import Bot

# Load environment variables
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)

updates = bot.get_updates()
if not updates:
    print("No messages yet. Send a message to your bot first!")
else:
    for update in updates:
        chat = update.message.chat
        print(f"Chat ID: {chat.id} | Chat Name: {chat.title or chat.first_name}")
