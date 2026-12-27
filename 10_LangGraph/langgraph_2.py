# Multiple Nodes LangGraph

# START --> Anlayze --> feedback --> END
from langgraph.graph import StateGraph, START, END
import streamlit as st
# TypedDict is defining which class is used as state memory
# State Memory will be used by all the nodes
from typing_extensions import TypedDict

# Create the state Memory
class StudentState(TypedDict):
    name: str
    marks: int
    result: str
    feedback: str

# Node1--> Anlayze
# By default, return value from a node store the data in the state Memory
def Anlayze_node(state: StudentState):
    if state['marks']>=40:  # marks will enter later from the output panel
        res="pass"
    else:
        res="Fail"
    return{"result":res}
# Node2--> Feedback

def Feedback_node(state: StudentState):
    if state['result']=="pass":
        feed=" good"
    else:
         feed="need imporve"

    return {"feedback":feed}

graph=StateGraph(StudentState)
graph.add_node("Anlayze",Anlayze_node)
graph.add_node("Feedback",Feedback_node)

graph.add_edge(START,"Anlayze")
graph.add_edge("Anlayze", "Feedback")
graph.add_edge("Feedback", END)

app=graph.compile()
st.title("Welcome to Multpile Nodes LangGraph..")
st.subheader("Multiagent System")

name1=st.text_input("Enter the Student Name")
marks1=st.number_input("Enter the marks")


if st.button("Get your Feedback") and name1 and marks1:
    #  inside invoke() function we need to pass initial memory state
    output=app.invoke({"name":name1, "marks":marks1, "result": "", "feedback": ""})
    st.write(f"{output["result"]},{output["feedback"]}")