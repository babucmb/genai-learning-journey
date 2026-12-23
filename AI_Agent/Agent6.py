# Agent6 : ReACT (Reasoning + Acting)# Building Agent unsing Langchain

# Libraries
import os
from dotenv import load_dotenv

import requests   # to send the HTTP request to a website
import streamlit as st

from langchain_groq import ChatGroq   # langchain will help to connect with Groq 
from langchain_core.tools import tool    # used  to define which is the tool in the code
from langchain.agents import create_agent    # this function will help to create the agent

# load the api key
load_dotenv()

# initialize the llm
llm = ChatGroq(
    model = "openai/gpt-oss-120b",
    api_key = os.environ["GROQ_API_KEY"]
)

st.title("ReACT Agent")
query = st.text_input("Ask me about Weather or Country")


# doc string : To inform the what is the use of this particular tool
@tool       # This decorator defining this function as a agent tools
def get_weather(city):
    """Get the current weather for a city"""
    url = f"https://wttr.in/{city}?format=j1"
    
    data = requests.get(url).json()
    data1 = data["current_condition"][0]
    
    updated_data = f"""
                            Temperature : {data1["temp_C"]},
                            Humidity : {data1["humidity"]},
                            Visibility : {data1["visibility"]},
                            WindSpeed Kmph : {data1["windspeedKmph"]}"""
                            
    return updated_data
    
    
@tool
def get_country_info(country):
    """This tool will help to find out country information"""
    
    url = f"https://restcountries.com/v3.1/name/{country}"
    
    data = requests.get(url).json()

    pop = data.get("population")
    lang = data.get("languages")
    city = data.get("capital")
    fest = data.get("festival")
    
    updated_data = f"""
                    Population : {pop}
                    Language : {lang}
                    Capital City : {city}
                    Festival : {fest}"""
    
    
    return updated_data


# Creating Agent using Langchain
agent = create_agent(
                    model = llm,
                    tools = [get_weather, get_country_info],
                    system_prompt = ("You are a helpful Assistant. Use the available tool to reply the query"
                                     "You can use the Weather and Country tools to answer the query"
                                     "Always perform and write the every below given information"
                                     "Thought : Write on the output what information you needed and why"
                                     "Action : Write the names of the tools which you are using to answer the query"
                                     "Observation : Write the result of the tools used"
                                     "write Thought, Action, Observation in the output"
                                     )
                    
)

if st.button("Get Data") and query:
    response = agent.invoke({      # calling the agent, this agent further will call the llm and tool
            "messages" : [
                {
                    "role" : "user",
                    "content" : query
                }
            ]
    })
    
    st.write(response["messages"][-1].content)