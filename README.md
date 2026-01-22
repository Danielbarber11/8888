# Telegram Movie Scraper

This project contains a Python script to scrape a Telegram channel for video files and create a `movies.json` file for use in a movie gallery website.

## Features

- **Bypass Limits**: Uses a user session (API ID/Hash) to bypass the 20MB download limit and access the full message history.
- **Full Indexing**: Iterates through the entire history of the channel to collect all video files.
- **Data Extraction**: For each movie, it extracts the filename, file size, and a link to the message.
- **JSON Output**: Saves the collected data into a `movies.json` file.

## Setup

1. **Clone the repository:**

   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your credentials:**

   You need to provide your Telegram API credentials. You can do this in two ways:

   - **Option 1: Environment Variables (Recommended)**

     Set the following environment variables:

     ```bash
     export TELEGRAM_API_ID="YOUR_API_ID"
     export TELEGRAM_API_HASH="YOUR_API_HASH"
     ```

   - **Option 2: Edit the script**

     Open `generate_movie_database.py` and replace the placeholder values for `API_ID` and `API_HASH` with your actual credentials.

     ```python
     API_ID = "YOUR_API_ID"
     API_HASH = "YOUR_API_HASH"
     ```

## Usage

1. **Run the script:**

   ```bash
   python generate_movie_database.py
   ```

2. **Interactive Login:**

   The first time you run the script, you will be prompted to enter your phone number, a code sent to you on Telegram, and your 2FA password (if you have one). This will create a `.session` file in the project directory, which will be used for subsequent runs.

3. **Output:**

   The script will generate a `movies.json` file in the project directory with the collected movie data.

## AI Enrichment

For instructions on how to enrich the `movies.json` file with additional details like synopses and posters using the Gemini API, please refer to the `AI_ENRICHMENT.md` file.

## Disclaimer

This script is for educational purposes only. Please ensure you have the right to access and use the content from the Telegram channel you are scraping.
