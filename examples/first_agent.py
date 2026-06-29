from crewai import Agent
from dotenv import load_dotenv

load_dotenv()

weather_agent = Agent(
    role="Weather Expert",
    goal="Provide weather information clearly",
    backstory="You are an expert meteorologist.",
    verbose=True,
)

print(weather_agent.role)
print(weather_agent.goal)

