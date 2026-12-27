# Langgraph with conditional edge:- It helps to handle different Conditional Edges
# START -> Analyse- Conditional Edge -> Success Node OR Revision Node -> ED
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict
import streamlit as st

# State Memory
class StudentState(TypedDict):
        name: str
        marks: int
        result: str
        feedback: str

# Node1 :- Analyse NOde
def Analyse_node(state):
        if state['marks']>=40:
                res="pass"
        else:
                res="fail"
        return {"result":res}

# Node2
def Success_node(state):
        #if state['result']=="pass":
        return{"feedback":"Congratulation you Made it.."}
        #return {}
# Node3:- Revision node
def Revision_node(state):
        return{"feedback": "Practice Again.."}

# Routing Function:- Conditional edge will use this function for making the decision
def decide(state):
        if state['result']=="pass":
                return "Excellent"
        else:
                return "Practice"


# START -> Analyse- Condition edge ->  Success Node or Revision Node -> END
graph=StateGraph(StudentState)

graph.add_node("Analyze", Analyse_node)
graph.add_node("Success", Success_node)
graph.add_node("Revision", Revision_node)

graph.add_edge(START, "Analyze")
graph.add_conditional_edges(
        "Analyze",
        decide,
        {
                "Excellent":"Success",
                "Practice":"Revision"
        }
)
graph.add_edge("Success", END)
graph.add_edge("Revision", END)

app=graph.compile()

st.title("Conditiona Edge LangGraph")
marks1=st.number_input("Enter your marks")

if st.button("check feedback") and marks1:
        output=app.invoke({"marks":int(marks1), "result":"", "feedback":""})
        st.info(output["feedback"])
        
