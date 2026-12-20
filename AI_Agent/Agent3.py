# Building Agent Using LangChain
# Agent is making the decision if we should take umbrella or not 
# Libraries
import os
from dotenv import load_dotenv
import requests # TO Send the http request to a website
import streamlit as st

from langchain_groq import ChatGroq # Langchain will help to connect with Groq platform 
from langchain_core.tools import tool # used to define which is the tool in the code
from langchain.agents import create_agent # this function will help to creatte the agent 

# load the api key 
load_dotenv()

# Initialize the LLM
llm = ChatGroq(
        model = "openai/gpt-oss-120b",
        api_key= os.environ["GROQ_API_KEY"]
)
st.title("Decision Making RSI Agent")
city=st.text_input("Enter the City Name")

# doc string : to inform the agent what is the use of this particular tool


@tool
def get_weather(city: str):
    """Get the current weather information for a city."""

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )

    response.raise_for_status()

    # Check whether API returned valid JSON
    try:
        data = response.json()
    except requests.exceptions.JSONDecodeError:
        return f"Weather API returned invalid data: {response.text[:300]}"

    current = data["current_condition"][0]

    updated_data = f"""
    City: {city}
    Temperature: {current['temp_C']} °C
    Humidity: {current['humidity']}%
    Visibility: {current['visibility']} km
    Wind Speed: {current['windspeedKmph']} km/h
    Weather: {current['weatherDesc'][0]['value']}
    """

    return updated_data

# creating agent using langchain
agent=create_agent(
                model=llm,
                tools=[get_weather],
                system_prompt="You are a helpful weather analyzer Assistant." \
                " Use the available tool." \
                "Take the decision if we should carry umbrella or not based on the weather"


)

if st.button("Get Weather") and city:

    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": f" Today should i take umbrella in  {city}. Use the available tool to get weather ."
            }
        ]
    })

    st.write(response["messages"][-1].content)