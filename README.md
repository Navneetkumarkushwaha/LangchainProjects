# LangchainProjects

A collection of small LangChain / LangGraph experiments built with Google Gemini models, used to explore document Q&A, tool-calling agents, and conversation memory (in-memory and Postgres-backed).

## Projects

### [ChatAgent_Doc/](/ChatAgent_Doc)
A document Q&A assistant. It loads `.txt`, `.md`, and `.pdf` files from the `My Documents` folder, builds a context string from their contents, and answers a user's question about them using Gemini.

- Entry point: [main.py](/ChatAgent_Doc/main.py)
- Dependencies: [requirements.txt](/ChatAgent_Doc/requirements.txt)

### [LangchainFirstProjects/](/LangchainFirstProjects)
Introductory LangChain examples and a weather agent that uses tool calling to fetch live weather data.

- [main.py](/LangchainFirstProjects/main.py) — minimal example that invokes a Gemini chat model directly.
- [WeatherAgent.py](/LangchainFirstProjects/WeatherAgent.py) — a single-turn agent with `get_weather` and `get_location` tools, built with `langchain.agents.create_agent`.
- [WeatherAgent_InMemory.py](/LangchainFirstProjects/WeatherAgent_InMemory.py) — same agent extended with `InMemorySaver` to persist conversation state across multiple turns in a thread.

### [WeatherAIAgentMemory/](/WeatherAIAgentMemory)
Further iterations of the weather agent focused on conversational memory.

- [WeatherAgent_InMemory.py](/WeatherAIAgentMemory/WeatherAgent_InMemory.py) — interactive loop version of the weather agent using `InMemorySaver` for short-term memory.
- [main_supabase.py](/WeatherAIAgentMemory/main_supabase.py) — same agent backed by `PostgresSaver`, persisting conversation checkpoints to a Supabase Postgres database.

## Prerequisites

- Python 3.10+
- API keys/credentials as needed per project (see below)

## Setup

Each project folder is self-contained. From the project folder you want to run:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt   # if the folder has one, otherwise install packages used in the script
```

Create a `.env` file in the project folder (this is git-ignored and must never be committed) with the variables it needs:

```
GOOGLE_API_KEY=your-google-api-key
OPENWEATHER_API_KEY=your-openweather-api-key   # WeatherAgent / WeatherAIAgentMemory scripts
SUPABASE_DB_URI=your-supabase-postgres-uri     # main_supabase.py only
```

## Running

```powershell
python main.py
# or
python WeatherAgent.py
python WeatherAgent_InMemory.py
python main_supabase.py
```

Each script prompts for input on the command line.

## Security note

`.env` files are listed in [.gitignore](/.gitignore) and must not be committed. Never commit real API keys or database credentials.