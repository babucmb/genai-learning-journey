# Agent --> LLM+tools+Memory 
# It can consist with tools and Memory actions for past prompts

# Libraries
#Helps in importing API key from .env file
import os
from dotenv import load_dotenv
import requests
import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent

# This is the memory of the agent
# This libary will help to reserve the space in RAM
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()  # load the api key
# intitalize the LLM
llm = ChatGroq(
    model = "openai/gpt-oss-120b",
    api_key = os.environ["GROQ_API_KEY"]
)
st.title("Agent With LangGraphMemory")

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

# Creating memory object to store the data
# InMemorySaver will help to create memory object: reserve the space in RAM
# cache_resource will preserve the memory in one session of streamlit
# After restarting the application, memory will reset

memory=st.cache_resource(InMemorySaver)
agent=create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt=(
        "You are a weather assistant. Use the available tool to answer the"
        " query"
    ),
    checkpointer=memory,  # Defining agent memory

)
# chat_input() : this will recive input in the form of long conversatin
user_input=st.chat_input()
# creating a chat list for a particular streamlit session
if "chat" not in st.session_state:
    st.session_state.chat=[]

# write all the message in this chat list on the screen
for msg in st.session_state.chat:
    st.chat_message(msg["role"]).write(msg["content"]) # printing the content for particular role
if user_input:
    # display the user query imidiatly after the user ask the question
    st.chat_messagee("user").write(user_input)
    response=agent.invoke(
        {
            "message": [{"role": "user","content":user_input}]
        },
        config={"configurable":{"thread_id":"1"}} # unique id for same conversation

    )
    answer=response["messages"][-1].content
    st.chat_message("assistant").write(answer)
    st.session_state.chat.append({"role": "user","content":user_input})
    st.session_state.chat.append({"role": "assistant","content":answer})
