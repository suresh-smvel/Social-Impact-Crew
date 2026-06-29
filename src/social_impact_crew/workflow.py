import os

from dotenv import load_dotenv
from litellm import completion

from .services import (
    format_pollution_report,
    format_weather_report,
    get_coordinates,
    get_pollution,
    get_weather,
)

load_dotenv()

GROQ_MODEL = "groq/llama-3.3-70b-versatile"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"


MEME_STYLES = {
    "1": "Funny",
    "2": "Savage",
    "3": "Motivational",
    "4": "Instagram",
}


def build_city_reports(city):
    location = get_coordinates(city)

    if location is None:
        return None

    weather = get_weather(location["latitude"], location["longitude"])
    pollution = get_pollution(location["latitude"], location["longitude"])

    return {
        "location": location,
        "weather": weather,
        "pollution": pollution,
        "weather_report": format_weather_report(weather),
        "pollution_report": format_pollution_report(pollution),
    }


def create_awareness_meme(weather_report, pollution_report, meme_style):
    prompt = f"""
You are a Chennai meme creator.

Weather Report:
{weather_report}

Pollution Report:
{pollution_report}

Create ONE {meme_style} Tanglish environmental awareness meme.

STRICT RULES:
- Write ONLY in Tanglish (Tamil using English alphabets).
- Never use Tamil script.
- Mention the weather naturally.
- Mention AQI naturally.
- Mention PM2.5 naturally.
- Mention humidity if suitable.
- Use Chennai slang like Dei, Machi, Bro, Semma, Vera level, Therikka.
- Use 2-4 emojis.
- Maximum 60 words.
- Output ONLY the meme.
"""

    response = completion(
        model=GROQ_MODEL,
        api_key=os.getenv("GROQ_API_KEY"),
        api_base=GROQ_BASE_URL,
        messages=[
            {
                "role": "system",
                "content": "You create short Tanglish environmental awareness memes.",
            },
            {"role": "user", "content": prompt},
        ],
    )

    return response.choices[0].message.content
