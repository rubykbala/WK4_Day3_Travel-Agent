# Load settings from the project's .env file.
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew

# Read OPENAI_API_KEY and MODEL from .env.
load_dotenv()

# Stop with a clear message if the API key is missing.
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is missing. Add it to your .env file.")

# Use the model from .env, with a default if MODEL is not set.
model = os.getenv("MODEL", "openai/gpt-4o-mini")

# Ask the user which city to plan for.
city = input("Which city would you like to visit? ")

# Define the travel planner and the person it is helping.
planner = Agent(
    role="Travel Planner",
    goal="Suggest exactly three interesting places to visit in the city the user names.",
    backstory=(
        "You are a thoughtful travel planner helping visitors who want a short, "
        "useful list of places to explore. You choose well-known or locally "
        "distinctive sights and explain each suggestion clearly."
    ),
    llm=model,
    verbose=True,
)

# Give the agent one task and specify the format of its answer.
task = Task(
    description=(
        "Suggest exactly 3 places to visit in {city}. "
        "Choose places that are genuinely in that city."
    ),
    expected_output=(
        "A numbered list containing exactly 3 places. For each place, include "
        "its name, one brief reason to visit, and one practical tip. "
        "Keep the whole answer concise."
    ),
    agent=planner,
)

# Assemble a crew with this agent and task.
crew = Crew(
    agents=[planner],
    tasks=[task],
    verbose=True,
)

# Run the crew, providing the city to fill the {city} placeholder.
result = crew.kickoff(inputs={"city": city})

# Print the final answer.
print(result)