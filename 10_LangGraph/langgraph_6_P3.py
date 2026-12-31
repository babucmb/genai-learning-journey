# Langgraph with Human in loop

# Langgraph automatically begin from START and stop at END.

# START -> Exam_agent -> Performance_agent -> Placement_agent -> END

# Today we will learn how to HALT the graph 
# When we invoke the graph, by default it don't stop

import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict

# to stop the graph in the middle / for human in loop
from langgraph.types import interrupt, Command    # help to interrupt the graph
from langgraph.checkpoint.memory import MemorySaver  # help to store the previous graph detail
import uuid  # assign the universal unique number

import streamlit as st

load_dotenv()

# initialize the LLM
llm = ChatGroq(
                model = "openai/gpt-oss-120b",
                api_key = os.getenv("GROQ_API_KEY"),
                temperature = 0.7
)

# State memory
class State_Memory(TypedDict):
    name : str
    topic : str
    question : str
    answer : str
    correct_answer : str
    performance : str
    placement : str

# creating the exam_agent
# exam_agent node will create the question
def exam_agent(state : State_Memory):
    response = llm.invoke(f"Create a MCQ about {state['topic']} with options A,B,C,D. Ends with ANSWER: X")
    question1, correct_answer1 = response.content.split("ANSWER:")
    return {"question" : question1.strip(), "correct_answer" : correct_answer1.strip()}

# performance agent node
def performance_agent(state : State_Memory):

    # human in loop
    answer = interrupt("Enter your Answer : either A, B, C, D")

    prompt = (
        f"MCQ: {state['question']} , Correct option: {state['correct_answer']}"
        f"Selected option: {answer}, Give score out of 100 and one tip"
    )

    # calling the llm
    response2 = llm.invoke(prompt)

    # this return statement will store the response of the llm inside the state memory 
    return {"performance" : response2.content}

# placement agent node
def placement_agent(state : State_Memory):
    prompt = (f"Here is the performance {state["performance"]}, please give suggestion on placemnt of this candidate")

    # call the llm with given prompt
    response3 = llm.invoke(prompt)

    # store back the placement advise given by llm to state memory
    return {"placement" : response3.content}

# build the graph
# START -> Exam_agent -> Performance_agent -> Placement_agent -> END

# i don't want to create this graph multiple times
# the moment you will receive the answer from outside, streamlit rerun
@st.cache_resource
def build_app():
    graph = StateGraph(State_Memory)
    graph.add_node("Exam", exam_agent)
    graph.add_node("Performance", performance_agent)
    graph.add_node("Placement", placement_agent )
    graph.add_edge(START, "Exam")
    graph.add_edge("Exam", "Performance")
    graph.add_edge("Performance", "Placement" )
    graph.add_edge("Placement" , END)
    app = graph.compile(checkpointer = MemorySaver())
    return app

app = build_app()


st.title("Langgraph with Human-in-loop")

name1 = st.text_input("Enter your Good Name")
topic1 = st.text_input("Enter topic")

if st.button("Generate Question") and name1 and topic1:
    # uuid helps to predict the saved graph uniquely in the memory
    st.session_state.thread_id = str(uuid.uuid4())  # created a unique id
    config = {"configurable" : {"thread_id" :st.session_state.thread_id}}
   
    result = app.invoke(
                   {
                       "name" : name1, 
                       "topic" : topic1,
                       "question" : "",
                       "answer" : "",
                       "correct_answer" : "",
                       "performance" : "",
                       "placement" : ""
                   }, config 
               )

    st.write(result['question'])
    answer = st.text_input("Enter the Answer : A,B, C, D")
    st.session_state.answer = answer

if st.button("Get Result"):
    # uuid helps to predict the saved graph uniquely in the memor
    config = {"configurable" : {"thread_id" :st.session_state.thread_id}}
        
    result = app.invoke(Command(resume = st.session_state.answer), config)
    st.write("MY PERFORMANCE: ", result["performance"] )
    st.write("MY PLACEMENT: ", result["placement"] )

