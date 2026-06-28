from crewai import Task
from meme_agent import meme_agent

def create_meme_task(weather_report, pollution_report, meme_style):

    return Task(
        description=f"""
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
- Use Chennai slang like:
  Dei
  Machi
  Bro
  Semma
  Vera level
  Therikka

Style Guide:
- Funny → Comedy
- Savage → Roast people
- Motivational → Inspire people
- Instagram → Reel caption style

Use 2-4 emojis.

Maximum 60 words.

Output ONLY the meme.
""",

        expected_output="One Tanglish awareness meme.",

        agent=meme_agent,
    )