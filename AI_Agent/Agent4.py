# Building Agent using Langchain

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

st.title("Country Population & Language Agent using Langchain")
country = st.text_input("Enter the Country Name")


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
    lang=data.get("languages")
    festival=data.get("festival")
    captial=data.get("captial")
    updated_data=f"""
                Population:{pop},
                languages:{lang},
                festival:{festival},
                captial:{captial}

"""
    
    return updated_data


# Creating Agent using Langchain
agent = create_agent(
                    model = llm,
                    tools = [get_weather, get_country_info],
                    system_prompt = """You are a helpful Assistant. 
                                    Use the available tool to reply the population detail"""
                    
)

if st.button("Get Capital City") and country:
    response = agent.invoke({      # calling the agent, this agent further will call the llm and tool
            "messages" : [
                {
                    "role" : "user",
                    "content" : f"Please tell me weather condition of captial of this {country}. Use the available tool"
                }
            ]
    })
    
    st.write(response["messages"][-1].content)