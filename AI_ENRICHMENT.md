# AI Enrichment with Gemini API

This guide provides a conceptual overview and example code for using the Gemini API to automatically enrich your `movies.json` database with additional details like synopses, posters, and genres.

## 1. Get a Gemini API Key

First, you need to obtain an API key from Google AI Studio. You can find instructions on how to do this on the official Google AI documentation.

## 2. Install the Gemini Client Library

You'll need to install the `google-generativeai` library to interact with the Gemini API.

```bash
pip install google-generativeai
```

## 3. Create an Enrichment Script

Create a new Python script, for example, `enrich_movie_data.py`, to handle the enrichment process. This script will read your `movies.json` file, process each movie, and then write the enriched data back to a new file.

Here's an example of what the script might look like:

```python
import google.generativeai as genai
import json
import os

# --- Configuration ---
# Your Gemini API key
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'YOUR_GEMINI_API_KEY')

# Input and output files
INPUT_FILE = 'movies.json'
OUTPUT_FILE = 'movies_enriched.json'

# Configure the Gemini client
genai.configure(api_key=GEMINI_API_KEY)

def get_movie_details(filename):
    """
    Uses the Gemini API to get enriched details for a movie based on its filename.
    """
    try:
        model = genai.GenerativeModel('gemini-pro')
        # We can improve the prompt to get more accurate results
        prompt = f"Extract the following details for the movie from the filename '{filename}': title, year, a brief synopsis, and a publicly available URL for a movie poster. Return the result as a JSON object with the keys 'title', 'year', 'synopsis', and 'poster_url'."

        response = model.generate_content(prompt)

        # The response from Gemini might need some cleaning up to be valid JSON
        # This is a simple example and might need to be adjusted
        cleaned_response = response.text.replace('```json', '').replace('```', '').strip()
        return json.loads(cleaned_response)

    except Exception as e:
        print(f"An error occurred while fetching details for '{filename}': {e}")
        return None

def main():
    """
    Reads the movie data, enriches it with the Gemini API, and saves it to a new file.
    """
    # Read the existing movie data
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        movies = json.load(f)

    enriched_movies = []

    for movie in movies:
        print(f"Enriching movie: {movie['filename']}")
        details = get_movie_details(movie['filename'])

        if details:
            movie.update(details)
            enriched_movies.append(movie)
        else:
            # If we fail to get details, we can still keep the original data
            enriched_movies.append(movie)

    # Save the enriched data to a new file
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(enriched_movies, f, indent=4, ensure_ascii=False)

    print(f"Enriched movie data saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    if GEMINI_API_KEY == 'YOUR_GEMINI_API_KEY':
        print("ERROR: Please set your GEMINI_API_KEY in the script or as an environment variable.")
    else:
        main()
```

## 4. Run the Enrichment Script

Once you have your `movies.json` file, you can run the enrichment script to generate a new file with the additional details.

```bash
python enrich_movie_data.py
```

This will create a `movies_enriched.json` file with the new data, which you can then use in your movie gallery website.
