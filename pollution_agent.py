from crewai import Agent
from llm_config import llm

pollution_agent = Agent(
    role="Pollution Analyst",
    goal="Analyze air quality and pollution levels",
    backstory="You are an environmental scientist.",
    llm=llm,
    verbose=False   
)