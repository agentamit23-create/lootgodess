# Wishlink Auto Forward Bot (Heroku Ready)

This bot forwards all messages (including from restricted channels, if the bot’s user is a member)
and automatically replaces any links inside messages with Wishlink affiliate URLs.

## Deployment Steps

1. Go to [https://dashboard.heroku.com](https://dashboard.heroku.com)  
2. Create a new **Heroku app**  
3. Upload this folder as a ZIP  
4. In **Settings → Config Vars**, add:

| Key | Value |
|-----|--------|
| API_ID | your Telegram API ID |
| API_HASH | your Telegram API Hash |
| BOT_TOKEN | your bot token (from @BotFather) |
| SOURCE_CHANNEL | -1001423395942 |
| DEST_CHANNEL | -1001576600946 |
| WISHLINK | https://www.wishlink.com/lootgoddess?redirect= |

5. Go to **Resources** → enable the **worker** dyno.

Your bot will now auto‑forward messages from the source channel to your destination channel,
replacing all product links with your Wishlink affiliate link.
