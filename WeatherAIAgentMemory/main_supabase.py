from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.checkpoint.postgres import PostgresSaver
import os
import requests

load_dotenv()

DB_URI = os.getenv("SUPABASE_DB_URI")
if not DB_URI:
    raise SystemExit("Set SUPABASE_DB_URI in .env (Supabase Postgres connection string).")


def get_weather(city: str):
    """Get weather for a given city.
    Return the temperature_fahrenheit value in Fahrenheit label for locations such as US, Liberia, Burma"""
    params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_API_KEY"),
        "units": "metric",
    }
    response = requests.get("http://api.openweathermap.org/data/2.5/weather", params=params)
    data = response.json()
    if "main" not in data:
        return data
    temperature_fahrenheit = data["main"]["temp"] * 9 / 5 + 32
    return data, {"temperature_fahrenheit": temperature_fahrenheit}


def get_location():
    """Get user's current location. Use this when the user asks about weather."""
    response = requests.get("https://ipapi.co/json/", headers={"User-agent": "your-bot 0.1"})
    data = response.json()
    return f"{data['city']}, {data.get('country_name')}"


llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    temperature=0.7,
)
system_prompt = """
You are a helpful weather assistant. 
YOUR WORKFLOW:
1. If the user asks about weather WITHOUT specifying a location, you MUST:
   - First call get_location() to find their location
   - Then call get_weather(city) with that location

2. If the user provides a city, call get_weather(city) directly.

3. If User provides wrong name of city then you first identify correct city e.g. Bengalore is Bengaluru

4. Use your knowledge to determine which temperature unit is standard for the given location.

5. Present the weather information including temperature, condition, wind speed, and any other relevant details.

"""

with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
    checkpointer.setup()
    agent = create_agent(
        model=llm,
        tools=[get_weather, get_location],
        system_prompt=system_prompt,
        checkpointer=checkpointer
    )

    while True:
        user_query = input("Enter your query: ")
        if user_query in ['bye', 'quit', 'exit']:
            break
        response = agent.invoke({"messages": [{'role': 'user', 'content': user_query}]},
                                {"configurable": {"thread_id": "1"}})
        # for i in response['messages']:
        #     if i.type == 'human':
        #         print("You: ", i.content)
        #     if i.type == 'ai' and i.content:
        #         print("Agent: ", i.content)

        content = response['messages'][-1].content
        print(content if isinstance(content, str) else content[0]['text'])







