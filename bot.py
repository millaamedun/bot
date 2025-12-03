from telethon import TelegramClient, events
import os
import asyncio

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")

source_channel = os.getenv("SOURCE_CHANNEL")
target_channel = os.getenv("TARGET_CHANNEL")

old_username = os.getenv("OLD_USERNAME")
new_username = os.getenv("NEW_USERNAME")

client = TelegramClient("session_name", api_id, api_hash)

@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    try:
        if event.message.text:
            text = event.message.text

            cleaned = text.replace(old_username, new_username)

            await client.send_message(target_channel, cleaned)
            print("پیام اصلاح و ارسال شد ✔️")

    except Exception as e:
        print("Error:", e)


async def main():
    await client.start()
    print("ربات آماده است...")
    await client.run_until_disconnected()

asyncio.run(main())
