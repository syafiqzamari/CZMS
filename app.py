import os
import json
from telethon import TelegramClient
from dotenv import load_dotenv

# 1. Execute the dotenv loader
load_dotenv() 

api_id = os.getenv("TELEGRAM_API_ID")
api_hash = os.getenv("TELEGRAM_API_HASH")

client = TelegramClient('friend_style_transfer_session', api_id, api_hash)

async def get_friend_data_as_json(group_entity, friend_id):
    # We use a list to store all objects first
    dataset = []
    filename = f'friend_{friend_id}_style_transfer.json'
    
    print(f"Scraping style data from user {friend_id}...")
    
    async for message in client.iter_messages(group_entity, from_user=friend_id):
        if message.text and len(message.text) > 5:
            styled_text = message.text.replace('\n', ' ')
            
            # Append dictionary to our list
            dataset.append({
                "instruction": f"Rewrite the input in the messaging style of User {friend_id}",
                "input": "TODO: GENERATE_NEUTRAL_VERSION", 
                "output": styled_text
            })
            
            if len(dataset) % 100 == 0:
                print(f"Processed {len(dataset)} style pairs...")
    
    # 2. Save the entire list as a proper JSON array
    # Using 'w' to overwrite/create fresh
    with open(filename, 'w', encoding='utf-8') as f:
        # indent=4 makes it readable for you in the file manager
        json.dump(dataset, f, indent=4, ensure_ascii=False)
    
    print(f"Done! Saved {len(dataset)} training rows to {os.path.abspath(filename)}.")

async def main():
    try:
        group_id = -5279726273 
        friend_id = 1153284235 
        
        group_entity = await client.get_entity(group_id)
        
        # Check total message count
        stats = await client.get_messages(group_entity, limit=0, from_user=friend_id)
        print(f"Messages available for style training: {stats.total}")
        
        if stats.total > 0:
            await get_friend_data_as_json(group_entity, friend_id)
        else:
            print("No messages found from this friend.")
            
    except Exception as e:
        print(f"Error: {e}")

with client:
    client.loop.run_until_complete(main())