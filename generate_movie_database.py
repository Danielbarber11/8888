import asyncio
import json
import os

from telethon.sync import TelegramClient
from telethon.tl.types import InputPeerChannel

# --- Configuration ---
# Replace with your actual API ID and Hash
API_ID = os.environ.get('TELEGRAM_API_ID', 'YOUR_API_ID')
API_HASH = os.environ.get('TELEGRAM_API_HASH', 'YOUR_API_HASH')
SESSION_NAME = 'movie_scraper'

# The channel ID to scrape
# To get this, forward a message from the channel to a bot like @userinfobot
CHANNEL_ID = -1003559863333

# The output file for the movie data
OUTPUT_FILE = 'movies.json'

async def main():
    """
    Connects to Telegram, scrapes the channel for movies, and saves the data to a JSON file.
    """
    print("Connecting to Telegram...")
    # We use a user session to have full access to the channel history.
    # The first time you run this, you will be prompted to enter your phone number,
    # a code, and your 2FA password (if you have one).
    # A .session file will be created to store your session.
    async with TelegramClient(SESSION_NAME, API_ID, API_HASH) as client:
        print("Connected successfully.")

        # Ensure the channel entity is in the dialogs
        # This is a good practice to make sure we can access the channel
        await client.get_dialogs()
        entity = await client.get_entity(CHANNEL_ID)

        movies = []
        print(f"Starting to scrape channel: {entity.title}")

        # We iterate through the entire message history of the channel.
        # This can take a while for channels with a lot of messages.
        async for message in client.iter_messages(entity):
            # We are only interested in messages that contain a video file.
            if message.video:
                # Extract the filename and size from the video attribute.
                filename = message.video.attributes[0].file_name
                size_in_mb = round(message.video.size / (1024 * 1024), 2)

                # We generate a link to the message in the channel.
                # This is not a direct streamable link for a web player, but a link
                # to the message in Telegram.
                # Note: This link format works for private channels.
                message_link = f"https://t.me/c/{entity.id}/{message.id}"

                movie_data = {
                    'filename': filename,
                    'size_mb': size_in_mb,
                    'link': message_link
                }
                movies.append(movie_data)
                print(f"Found movie: {filename} ({size_in_mb} MB)")

        print(f"\nScraping complete. Found {len(movies)} movies.")

        # Save the collected data to a JSON file.
        # We use indent=4 to make the JSON file readable.
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            json.dump(movies, f, indent=4, ensure_ascii=False)

        print(f"Movie data saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    # We use asyncio.run() to execute the async main function.
    # This is the standard way to run async code in Python 3.7+.
    # We will handle the case where API_ID and API_HASH are not set.
    if API_ID == 'YOUR_API_ID' or API_HASH == 'YOUR_API_HASH':
        print("ERROR: Please set your API_ID and API_HASH in the script or as environment variables.")
        print("Creating an empty movies.json file.")
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            json.dump([], f, indent=4, ensure_ascii=False)
    else:
        asyncio.run(main())