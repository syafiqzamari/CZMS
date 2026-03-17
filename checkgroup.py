import os
from telethon import TelegramClient
from dotenv import load_dotenv

load_dotenv()

api_id = os.getenv("TELEGRAM_API_ID")
api_hash = os.getenv("TELEGRAM_API_HASH")
client = TelegramClient('id_finder_session', api_id, api_hash)

async def find_group_by_name(target_name):
    # Iterate through all your active chats
    async for dialog in client.iter_dialogs():
        # Check if the name you're looking for is in the dialog title
        if target_name.lower() in dialog.name.lower():
            print(f"Found Match: {dialog.name}")
            print(f"ID: {dialog.id}")
            print(f"Type: {'Channel/Megagroup' if dialog.is_channel else 'Small Group'}")
            print("-" * 20)

async def main():
    search_query = input("Enter the group name to search for: ")
    await find_group_by_name(search_query)

with client:
    client.loop.run_until_complete(main())