from crewai import Task
from weather_agent import weather_agent

weather_task = Task(
    description="""
    Analyze the weather of the given city.

    City: {city}

    Explain it simply.
    """,
    expected_output="Simple explanation",
    agent=weather_agent
)