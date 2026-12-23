import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
import requests
import streamlit as st

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", api_key=os.environ["GROQ_API_KEY"])

st.title("Agent With LangGraphMemory")


@tool
def get_weather(city: str):
  """Get the current weather for a city."""
  url = f"https://wttr.in/{city}?format=j1"
  data = requests.get(url).json()
  data1 = data["current_condition"][0]

  return f"""
    Temperature : {data1["temp_C"]},
    Humidity : {data1["humidity"]},
    Visibility : {data1["visibility"]},
    WindSpeed Kmph : {data1["windspeedKmph"]}"""


# Call () so memory holds the InMemorySaver instance, not CachedFunc
memory = st.cache_resource(InMemorySaver)()

agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt=(
        "You are a weather assistant. Use the available tool to answer the"
        " query"
    ),
    checkpointer=memory,
)

user_input = st.chat_input()

if "chat" not in st.session_state:
  st.session_state.chat = []

for msg in st.session_state.chat:
  st.chat_message(msg["role"]).write(msg["content"])

if user_input:
  st.chat_message("user").write(user_input)
  st.session_state.chat.append({"role": "user", "content": user_input})

  response = agent.invoke(
      {"messages": [{"role": "user", "content": user_input}]},
      config={"configurable": {"thread_id": "1"}},
  )

  answer = response["messages"][-1].content
  st.chat_message("assistant").write(answer)
  #st.session_state.chat.append({"role": "user","content":user_input})
  st.session_state.chat.append({"role": "assistant", "content": answer})
