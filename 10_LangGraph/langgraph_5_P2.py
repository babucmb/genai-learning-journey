# LangGraph with MultiAgents
# LangGraph with Agent Node
# START -> Exam_Agent -> Performace_agent -> Placement_agent -> END

import streamlit as st
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict
from langchain_groq import ChatGroq
import os
import re
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

class Exam_info(TypedDict):
    name: str
    topic: str
    question: str
    answer: str
    result: int
    performace: str

# Exam_agent: Grades the answer from state and stores the result
def Exam_agent(state: Exam_info):
    prompt = f"""
    Return ONLY a single integer value for marks out of 100 based on:
    Question: {state['question']}
    Answer: {state['answer']}
    """
    respone2 = llm.invoke(prompt)
    
    # Safely extract the integer score
    match = re.search(r"\d+", respone2.content)
    score = int(match.group()) if match else 0
    return {"result": score}

graph = StateGraph(Exam_info)
graph.add_node("Exam", Exam_agent)
graph.add_edge(START, "Exam")
graph.add_edge("Exam", END)
adi = graph.compile()

st.title("LangGraph with MultiAgent")
name1 = st.text_input("Enter your Name")
topic1 = st.text_input("Enter your Topic")

# Step 1: Generate and save the question in session_state
if st.button("Generate Question") and name1 and topic1:
    respone1 = llm.invoke(f"Generate one exam question about {topic1}")
    st.session_state["question"] = respone1.content

# Step 2: Show the question, take the user's answer, and invoke the graph
if "question" in st.session_state:
    st.info(st.session_state["question"])
    user_answer = st.text_input("Enter the answer")
    
    if st.button("Submit Answer") and user_answer:
        ajith_output = adi.invoke({
            "name": name1,
            "topic": topic1,
            "question": st.session_state["question"],
            "answer": user_answer,
            "result": 0,
            "performace": ""
        })
        st.success(f"Score: {ajith_output['result']} / 100")
