Tech Newsletter CrewAI Project

A two-agent CrewAI project that searches for recent technology news and turns the findings into a concise five-line newsletter.

## What the crew does

1. The **Researcher** uses `SerperDevTool` to search the web for three recent technology stories.
2. The Researcher task returns each story's headline, publisher, publication date, factual summary, and direct article URL.
3. The **Writer** uses the research passed to its task and formats it as a five-line newsletter. It has no search tool.
4. The crew runs the tasks in order with `Process.sequential` and returns the Writer's result when `crew.kickoff()` is called.

The handoff is explicit: the Writer task uses `context=[find]` to receive the Researcher task's result. Sequential order controls when tasks run; `context` supplies the prior task's output.

## Project files

- `news_crew.py` — agent, task, tool, crew, and execution setup.
- `.env` — optional local environment settings. Do not commit this file or share its contents.

## Requirements

- Python and the project's virtual environment
- CrewAI with its tools
- An OpenAI API key
- A Serper API key
- A model name accepted by your CrewAI setup

## Setup in Windows Command Prompt

Open CMD in the project folder and activate the virtual environment:

```cmd
venv\Scripts\activate
```

Install CrewAI and its tools:

```cmd
python -m pip install "crewai[tools]"
```

Set the required environment variables in that same CMD window. Replace each placeholder with your own value. Do not paste real keys into this README or commit them to GitHub.

```cmd
set OPENAI_API_KEY=your-openai-api-key
set SERPER_API_KEY=your-serper-api-key
set MODEL=your-model-name
```

These `set` values last only for the current CMD window. If the project instead reads settings from a `.env` file, use plain `NAME=value` entries, for example `SERPER_API_KEY=your-key`; do not put CMD syntax such as `set` or `export` in `.env`.

## Run

From the folder containing `news_crew.py`, with the virtual environment active and the environment variables set, run:

```cmd
python news_crew.py
```

Verbose output shows the crew's activity. The final newsletter should contain exactly five lines:

```text
Tech in 5 lines
1. Publisher | publication date: concise story
2. Publisher | publication date: concise story
3. Publisher | publication date: concise story
Why it matters: one concise takeaway
```

The Researcher task should request recent, distinct stories and require publication dates and direct source URLs. Review the source dates and claims before using the result.

## Concepts demonstrated

- **Agent:** A specialist defined by its role, goal, and backstory.
- **Tool:** `SerperDevTool` gives the Researcher web search capability; the Writer has no tools.
- **Task:** A defined assignment with an expected output and a responsible agent.
- **Context:** `context=[find]` passes the Researcher's result to the Writer.
- **Crew:** Coordinates the agents and tasks, applies the execution process, and returns the final task result.
- **Sequential process:** `Process.sequential` runs the Researcher task before the Writer task.
- **Kickoff:** `crew.kickoff()` starts the workflow.

## Troubleshooting

- **Missing environment variable:** Set `OPENAI_API_KEY`, `SERPER_API_KEY`, and `MODEL` in the same CMD window used to run the script.
- **`python-dotenv` cannot parse a line:** Check `.env` syntax. Use `NAME=value`; remove CMD prompts and `set`/`export` commands.
- **Search fails:** Confirm the Serper key is set and valid. Keep it private.
- **No recent or distinct stories:** Review the Researcher's verbose task result and verify each source page's publication date and URL.
