# Creating the First LangGraph

# Create a Single Node LangGraph
# Objective:- to understnd how to create the structure of langgraph

# Start --> Greating Node--> End

from langgraph.graph import StateGraph, START, END
import streamlit as st
# TypedDict lets us declare the shape (key+types)
# TypedDict is defining which class is used as state memory
from typing_extensions import TypedDict

# State memory:- used to store the information from all the nodes
class StudentState(TypedDict):
    name:str
    message:str
# Create the Node
def great_student(state: StudentState):
    return {"message": f"Hello, How are you {state["name"]}"}

# Create Graph
# Graph is the object here..
graph=StateGraph(StudentState)
# add_node("Node_name, Function_name") function is used to add the new node in graph
graph.add_node("Greeting_node",great_student)

# START --> Greeting_node --> END
graph.add_edge(START, "Greeting_node")
graph.add_edge("Greeting_node", END)

# Compile() function is used to make th graph runnable
app=graph.compile()
st.title("Welcome to LangGraph..")
st.subheader("Multiagent System")

name1=st.text_input("Enter the Student Name")
if st.button("GREET"):
    result=app.invoke({"name":name1,"message": ""})
    st.success(result["message"])
