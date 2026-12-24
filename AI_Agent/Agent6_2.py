import os
from urllib.parse import quote
from dotenv import load_dotenv
import requests
import streamlit as st

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent

load_dotenv()

groq_api_key = os.environ.get("GROQ_API_KEY", "")
if not groq_api_key:
    st.error("GROQ_API_KEY not found in environment or .env file.")
    st.stop()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=groq_api_key,
    temperature=0.2,
)

st.title("ReAct Agent: Weather, Countries & City Populations")
query = st.text_input("Ask about weather, countries, city populations, or anything else")


@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city using wttr.in."""
    try:
        url = f"https://wttr.in/{quote(city.strip())}?format=j1"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        current = data["current_condition"][0]
        return (
            f"City: {city}\n"
            f"Condition: {current.get('weatherDesc', [{}])[0].get('value', 'N/A')}\n"
            f"Temperature (C): {current.get('temp_C', 'N/A')}\n"
            f"Humidity (%): {current.get('humidity', 'N/A')}\n"
            f"Visibility (km): {current.get('visibility', 'N/A')}\n"
            f"Wind Speed (km/h): {current.get('windspeedKmph', 'N/A')}"
        )
    except Exception as exc:
        return f"Weather lookup failed for '{city}': {exc}"


@tool
def get_country_info(country: str) -> str:
    """Get country population, languages, capital, region, and currency from REST Countries."""
    try:
        url = f"https://restcountries.com/v3.1/name/{quote(country.strip())}"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if not isinstance(data, list) or not data:
            return f"No country data found for '{country}'."

        entry = data[0]
        name = entry.get("name", {}).get("common", country)
        population = entry.get("population", "N/A")
        capital = ", ".join(entry.get("capital", [])) or "N/A"
        region = entry.get("region", "N/A")
        languages = ", ".join(entry.get("languages", {}).values()) or "N/A"
        currencies = ", ".join(
            f"{v.get('name', '')} ({k})"
            for k, v in entry.get("currencies", {}).items()
        ) or "N/A"

        return (
            f"Country: {name}\n"
            f"Region: {region}\n"
            f"Capital: {capital}\n"
            f"Population: {population:,}" if isinstance(population, int) else f"Population: {population}\n"
            f"Languages: {languages}\n"
            f"Currencies: {currencies}"
        )
    except Exception as exc:
        return f"Country lookup failed for '{country}': {exc}"


@tool
def get_city_population(city: str) -> str:
    """Get approximate population, country, and coordinates for a city using Open-Meteo Geocoding."""
    try:
        url = "https://geocoding-api.open-meteo.com/v1/search"
        resp = requests.get(
            url,
            params={"name": city.strip(), "count": 3, "language": "en", "format": "json"},
            timeout=10,
        )
        resp.raise_for_status()
        results = resp.json().get("results") or []
        if not results:
            return f"No city population data found for '{city}'."

        lines = []
        for place in results:
            pop = place.get("population")
            pop_str = f"{pop:,}" if isinstance(pop, int) else "Not listed in geocoding API"
            lines.append(
                f"{place.get('name')}, {place.get('admin1', '')}, {place.get('country', '')} "
                f"| Population: {pop_str} "
                f"| Coords: ({place.get('latitude')}, {place.get('longitude')})"
            )
        return "\n".join(lines)
    except Exception as exc:
        return f"City population lookup failed for '{city}': {exc}"


system_prompt = (
    "You are a helpful ReAct assistant. "
    "Use get_weather for live weather, get_country_info for country-level facts, "
    "and get_city_population for city populations or locations. "
    "For general questions that do not need live tools, answer directly from your knowledge. "
    "If a user asks about festivals or cultural facts, clearly note that APIs do not supply them "
    "and answer concisely from general knowledge. "
    "In your final response, clearly include:\n"
    "Thought: what information was needed and why\n"
    "Action: which tool(s) were called (or 'None')\n"
    "Observation: concise summary of tool outputs (or 'N/A')\n"
    "Answer: final response to the user."
)

agent = create_agent(
    model=llm,
    tools=[get_weather, get_country_info, get_city_population],
    system_prompt=system_prompt,
)

if st.button("Get Data") and query.strip():
    with st.spinner("Reasoning and calling tools..."):
        response = agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": query.strip()},
                ]
            }
        )
    st.markdown(response["messages"][-1].content)
