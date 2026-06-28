from crewai import Agent
from llm_config import llm

weather_agent = Agent(
    role="Weather Reporter",
    goal="Provide weather information clearly",
    backstory="You are an expert meteorologist.",
    llm=llm,
    verbose=False   
)
