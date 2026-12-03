# CrewAI Travel Planner

A beginner-friendly Python project that asks for a city and uses a CrewAI agent to suggest exactly three places to visit. Each suggestion includes a brief reason to visit and a practical tip.

## What this project demonstrates

- Creating a CrewAI `Agent` with a role, goal, and backstory
- Giving the agent a clearly defined `Task` and expected output
- Combining the agent and task into a `Crew`
- Passing user input to the task with `crew.kickoff()`
- Using `verbose=True` to see the agent's progress
- Loading configuration from a local `.env` file instead of hard-coding an API key

## Requirements

- Python 3.10 or later
- An OpenAI API key
- Command Prompt on Windows (commands below)

## Setup on Windows

Open Command Prompt and move into the project folder. Since this folder name contains a space, put it in quotes:

```cmd
cd "Assignment_WK4_Day3_Travel Agent"
```

Create and activate a virtual environment, then install the dependencies:

```cmd
python -m venv venv
venv\Scripts\activate.bat
pip install crewai python-dotenv
```

## Environment variables

Create a file named `.env` in the project folder:

```env
OPENAI_API_KEY=your-openai-api-key
MODEL=openai/gpt-4o-mini
```

Replace the placeholder with your own key. Keep `.env` private and do not commit it to GitHub.

Add a `.gitignore` file in the project folder with:

```gitignore
.env
venv/
__pycache__/
```

## Run the planner

With the virtual environment active, run:

```cmd
python travel_planner.py
```

Enter a city when prompted. The agent will show its progress in the terminal and then return a concise numbered list of three places to visit.

## Project files

```text
travel_planner.py   Main CrewAI travel planner script
.env                Local API key and model settings (keep private)
.gitignore          Excludes private settings and generated files from Git
```

## Example output format

```text
1. Place name — brief reason to visit; practical tip
2. Place name — brief reason to visit; practical tip
3. Place name — brief reason to visit; practical tip
```
