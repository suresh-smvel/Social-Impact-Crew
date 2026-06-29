from crewai import Agent, Task


weather_agent = Agent(
    role="Weather Expert",
    goal="Explain weather conditions",
    backstory="You are a weather expert.",
)

weather_task = Task(
    description="Explain why summer is hot.",
    agent=weather_agent,
    expected_output="Simple explanation",
)

print(weather_task.description)

