import sys
sys.stdout.reconfigure(encoding="utf-8")

from crewai import Crew

from weather_agent import weather_agent
from pollution_agent import pollution_agent
from meme_agent import meme_agent

from weather_task import weather_task
from pollution_task import pollution_task
from meme_task import create_meme_task

from tools import (
    get_coordinates,
    get_weather,
    get_pollution,
    format_weather_report,
    format_pollution_report
)

# --------------------------------------------------

print("\n" + "=" * 60)
print("🌍 SOCIAL IMPACT CREW")
print("AI-Powered Weather, Pollution & Tanglish Meme Generator")
print("=" * 60)

city = input("\n🏙 Enter City Name: ").strip().title()

print("\nChoose Meme Style")
print("-" * 25)
print("1. Funny 😂")
print("2. Savage 😎")
print("3. Motivational 💪")
print("4. Instagram 📱")

choice = input("\nEnter your choice (1-4): ").strip()

style_map = {
    "1": "Funny",
    "2": "Savage",
    "3": "Motivational",
    "4": "Instagram"
}

meme_style = style_map.get(choice, "Funny")

# --------------------------------------------------
# Fetch API Data
# --------------------------------------------------

location = get_coordinates(city)

if location is None:
    print("\n❌ City not found.")
    exit()

weather = get_weather(
    location["latitude"],
    location["longitude"]
)

pollution = get_pollution(
    location["latitude"],
    location["longitude"]
)

weather_report = format_weather_report(weather)
pollution_report = format_pollution_report(pollution)

# --------------------------------------------------
# Print Reports
# --------------------------------------------------

print("\n" + "=" * 60)
print(weather_report)

print("=" * 60)
print(pollution_report)

# --------------------------------------------------
# Meme Task
# --------------------------------------------------

meme_task = create_meme_task(
    weather_report,
    pollution_report,
    meme_style
)

crew = Crew(
    agents=[meme_agent],
    tasks=[meme_task],
    verbose=False
)

result = crew.kickoff()

# --------------------------------------------------
# Final Meme
# --------------------------------------------------

print("=" * 60)
print("😂 TANGGLISH AWARENESS MEME")
print("=" * 60)

print(result)