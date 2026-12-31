# LangGraph human-in-the-loop exam
import os
import re
import uuid

import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt
from typing_extensions import TypedDict


load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7,
)


class State_Memory(TypedDict):
    name: str
    topic: str
    question: str
    answer: str
    correct_ans: str
    performance: str
    placement: str


def exam_agent(state: State_Memory):
    response = llm.invoke(
        f"Create one multiple-choice question about {state['topic']} "
        "with exactly four options labeled A, B, C, and D. "
        "End the response with exactly 'ANSWER: X', where X is A, B, C, or D."
    )
    content = response.content.strip()
    answer_match = re.search(r"ANSWER:\s*([A-D])\b", content, re.IGNORECASE)
    correct_answer = answer_match.group(1).upper() if answer_match else ""

    return {
        "question": content,
        "correct_ans": correct_answer,
    }


def performance_agent(state: State_Memory):
    answer = interrupt("Please enter your answer (A, B, C, or D):")
    answer = str(answer).strip().upper()

    if answer not in {"A", "B", "C", "D"}:
        return {
            "answer": answer,
            "performance": "Invalid answer. Please choose A, B, C, or D.",
        }

    prompt = (
        f"MCQ: {state['question']}\n"
        f"Correct option: {state['correct_ans']}\n"
        f"Selected answer: {answer}\n"
        "Give a score between 0 and 1 and one short study tip."
    )
    response = llm.invoke(prompt)
    return {"answer": answer, "performance": response.content}


def placement_agent(state: State_Memory):
    prompt = (
        f"Performance result out of 1: {state['performance']}\n"
        "Analyze whether this performance is likely to support placement "
        "and provide one short, constructive tip."
    )
    response = llm.invoke(prompt)
    return {"placement": response.content}


@st.cache_resource
def load_graph():
    graph = StateGraph(State_Memory)
    graph.add_node("exam_node", exam_agent)
    graph.add_node("performance_node", performance_agent)
    graph.add_node("placement_node", placement_agent)
    graph.add_edge(START, "exam_node")
    graph.add_edge("exam_node", "performance_node")
    graph.add_edge("performance_node", "placement_node")
    graph.add_edge("placement_node", END)
    return graph.compile(checkpointer=MemorySaver())


app = load_graph()

st.title("LangGraph Human-in-the-Loop Exam")
name = st.text_input("Enter your name:")
topic = st.text_input("Enter topic:")

if st.button("Start Exam") and name and topic:
    st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.exam_started = True
    st.session_state.name = name
    st.session_state.topic = topic
    st.session_state.pop("exam_result", None)

if st.session_state.get("exam_started"):
    config = {"configurable": {"thread_id": st.session_state.thread_id}}
    initial_state = {
        "name": st.session_state.name,
        "topic": st.session_state.topic,
        "question": "",
        "answer": "",
        "correct_ans": "",
        "performance": "",
        "placement": "",
    }

    if "exam_result" not in st.session_state:
        st.session_state.exam_result = app.invoke(initial_state, config=config)

    result = st.session_state.exam_result
    interrupts = (
        result.get("__interrupt__")
        if isinstance(result, dict)
        else getattr(result, "__interrupt__", None)
    )

    if interrupts:
        st.info(interrupts[0].value)
        st.write(result["question"])
        answer = st.radio("Choose an answer:", ["A", "B", "C", "D"])

        if st.button("Submit Answer"):
            resumed = app.invoke(Command(resume=answer), config=config)
            st.session_state.exam_result = resumed
            st.rerun()
    else:
        st.success(f"Name: {result['name']}")
        st.write(result["question"])
        st.write("Performance:")
        st.write(result["performance"])
        st.write("Placement analysis:")
        st.write(result["placement"])