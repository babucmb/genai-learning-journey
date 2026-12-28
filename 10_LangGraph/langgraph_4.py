# LangGraph wiht Agent Node

# Node with LLM/Tools/Memory access is called Agent Node

#Libraries
import streamlit as st
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict

from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()
# initialize the LLM
llm=ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

# START -> AGENT NODE -> END
class Adhi_Memory(TypedDict):
    question:str
    answer:str

def agent_node(state: Adhi_Memory):
    respone=llm.invoke(state["question"])
    return{"answer":respone.content}

graph=StateGraph(Adhi_Memory)

graph.add_node("Memory", agent_node)

graph.add_edge(START, "Memory")
graph.add_edge("Memory",END)

adi=graph.compile()

st.title("LangGraph with Agent")
ques=st.text_input("Enter your Query")

if st.button("Generate Answer") and ques:
    ajith_output=adi.invoke({"question":ques,"answer":""})
    st.write(ajith_output["answer"])