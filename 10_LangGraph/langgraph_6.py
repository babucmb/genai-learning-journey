# Langgraph with Human in Loop
# This human in the loop helps to knows about the agent actions, and find about how it is preforming

# Langgraph automatically begin from START and stop at END

# START -> Exam_Agent -> Performace_agent -> Placement_agent -> END

# Today we will Learn how to HALT the Graph
# When we invoke the graph, by default it don't stop

import os
import re
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict
import streamlit as st
# To stop the graph in the middle/ for human in loop
from langgraph.types import interrupt, Command  # help to interrupt
from langgraph.checkpoint.memory import MemorySaver  # help to store the previous graph
import uuid

load_dotenv()

llm=ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)
class State_Memory(TypedDict):
    name: str
    topic: str
    question: str
    answer: str  # take the user/human reply/answer
    correct_answer: str
    performance: str
    placement: str

# creating exam_agent
# exam_agent node will create the question

def exam_agent(state: State_Memory):
    response=llm.invoke(f"Create a MCQ about {state['topic']} with options A,B,C,D. Ends with ANSWER: X")
    parts = re.split(r"\*?\*?ANSWER:\*?\*?\s*", response.content, maxsplit=1, flags=re.IGNORECASE)
    question1 = parts[0]
    correct_answer = parts[1].strip() if len(parts) > 1 else ""
    return {"question": question1.strip(),"correct_answer":correct_answer}
    #st.write(question)
    #st.write(correct_answer)

# Performance agent
def performace_agent(state: State_Memory):
    #Take the input from the user
    answer = interrupt("Enter input: A,B,C,D")

    prompt=(
    f"MCQ: {state['question']}, Correct option:{state['correct_answer']}"
    f"Selected option: {answer}, Give score out of 100 and one tip"
)
    response2=llm.invoke(prompt)
    return {"performance": response2.content}

def placement_agent(state: State_Memory):
    prompt=(f"Here is the performance {state['performance']}, please  give placement suggestion on")

    # call the llm with given prompt
    response3=llm.invoke(prompt)
    # store back the placement advise given by llm to state memory

    return {"placement" : response3.content}

# build th graph
# START -> Exam_Agent -> Performace_agent -> Placement_agent -> END
@st.cache_resource
def build_app():
    graph = StateGraph(State_Memory)
    graph.add_node("Exam", exam_agent)
    graph.add_node("performance", performace_agent)
    graph.add_node("placement", placement_agent)
    graph.add_edge(START, "Exam")
    graph.add_edge("Exam", "performance")
    graph.add_edge("performance", "placement")
    graph.add_edge("placement", END)
    app=graph.compile(checkpointer=MemorySaver())
    return app
app=build_app()



st.title("LangGraph with Human-in-Loop")
name1=st.text_input("Enter your Good Name")
topic1=st.text_input("Enter topic")

if st.button("Generate Question") and name1 and topic1:
    st.session_state.thread_id=str(uuid.uuid4())
    config={"configurable":{"thread_id": st.session_state.thread_id}}

    st.session_state.result =app.invoke(
        {
            "name":name1,
            "topic":topic1,
            "question": "",
            "answer": "",
            "correct_answer":"",
            "performance":"",
            "placement":""
        }, config
    )

if "result" in st.session_state:
    res = st.session_state.result
    st.write("### Question:")
    st.write(res["question"])

    # If paused at interrupt(), show input to resume
    if "__interrupt__" in res:
        user_ans = st.selectbox("Select your answer:", ["A", "B", "C", "D"])
        if st.button("Submit Answer"):
            config = {"configurable": {"thread_id": st.session_state.thread_id}}
            st.session_state.result = app.invoke(Command(resume=user_ans), config)
            st.rerun()
    else:
        st.write("MY PERFORMANCE:", res["performance"])
        st.write("MY PLACEMENT:", res["placement"])
