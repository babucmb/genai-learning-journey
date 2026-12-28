# LangGraph with MultiAgents
# LangGraph with Agent Node
# START -> Exam_Agent -> Performace_agent -> Placement_agent -> END
import streamlit as st
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict

from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

llm=ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)
class Exam_info(TypedDict):
    name: str
    topic: str
    result: int
    performace: str

# Exam_agent:- Generate a questions from LLM
# Receive the answer and store in state memory

# Peformace agent:- check the result from the state memory
# add  the performance based upone the result in the statememory

# Placement_agent:- giving reply if you are ready or not placement 
# Based upon the result and performance


# Exam_agent:- Generate a questions from LLM
# Receive the answer and store in state memory
def Exam_agent(state):
    respone1=llm.invoke(f"Generate one exam question about {state['topic']}")
    st.info(respone1.content)
    answer = st.text_input("Enter the answer")
    respone2=llm.invoke(f"Return a single integer value for marks out oof 100 based upon the given question {respone1.content} and Answer{answer}")
    st.write(respone2.content)
    return {"result":int(respone2.content)}

graph=StateGraph(Exam_info)
graph.add_node("Exam", Exam_agent)

graph.add_edge(START, "Exam")
graph.add_edge("Exam",END)
adi=graph.compile()

st.title("LangGraph with MultiAgent")
name1=st.text_input("Enter your Name")
topic1=st.text_input("Enter your Topic")

if st.button("Generate Answer") and name1 and topic1:
    ajith_output=adi.invoke({"name":name1, "topic":topic1,"result":None, "performace": ""})
    st.write(ajith_output["answer"])



    




# def Performace_agent(state):
