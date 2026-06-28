from crewai import Task
from pollution_agent import pollution_agent

pollution_task = Task(
    description="""
    Analyze pollution levels for the given city.

    City: {city}

    Give a simple pollution report.
    """,
    expected_output="Simple pollution report",
    agent=pollution_agent
)