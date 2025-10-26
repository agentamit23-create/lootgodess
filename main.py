from telethon import TelegramClient, events
import os, re

# Environment variables from Heroku
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
SOURCE_CHANNEL = int(os.getenv("SOURCE_CHANNEL", "-1001423395942"))
DEST_CHANNEL = int(os.getenv("DEST_CHANNEL", "-1001576600946"))
WISHLINK = os.getenv("WISHLINK", "https://www.wishlink.com/lootgoddess?redirect=")

client = TelegramClient('session', API_ID, API_HASH).start(bot_token=BOT_TOKEN)
URL_REGEX = r'(https?://[^\s]+)'

def replace_affiliate_links(text: str):
    return re.sub(URL_REGEX, lambda m: f"{WISHLINK}{m.group(0)}", text)

@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):
    new_text = replace_affiliate_links(event.raw_text or "")
    await client.send_message(DEST_CHANNEL, new_text, file=event.media)

client.run_until_disconnected()
