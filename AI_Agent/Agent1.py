# First AI Agent - Weather Predication

import os
from dotenv import load_dotenv
from groq import Groq
import requests  # send the HTTP request
import streamlit as st
load_dotenv()  # load the api key from the .env file

# creating client which will help to coneect with LLM on Groq cloud
# api_key : informing whihch API key we are using

client=Groq(api_key=os.environ["GROQ_API_KEY"])
st.title(":red[Weather Agent]")
st.subheader("Find the current weather report")
city=st.text_input("Enter City Name")

def get_weather(city):
    url=f"https://wttr.in/{city}?format=j1"  # url of website whihc is telling the current weather condition

    data=requests.get(url).json()

    data1=data["current_condition"][0]
    update_data=f"""
                    Temperature:{data1["temp_C"]}
"""
    

    return update_data


if st. button("Get Weather") and city:
    weather=get_weather(city)
    response=client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role" : "system",
                "content": "You are a helpful weather assistant"
            },
            {
                "role":"user",
                "content": f"What is the current weather condition in {city}. Use this weather data {weather}"
            }
        ]

    )

    st.write(response.choices[0].message.content)

