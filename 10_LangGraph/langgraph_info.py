# LangGraph:- is a framer work devloped by Langchain for building satefull, multi-steps AI Application and Agent workflow
# Pipline:-  User--> Router Agent--> 
#                                   AgentA  ---
#                                   AgentB  ---  ----> tools Nodes(multiple nodes)  -->  Response
#                                   AgentC  ---


# It allows developer to create AI Application in whihc different components perform different tasks and communicate with each other
# when we have to divide the taks into subtasks, that can perform mutiple ways..
# it moslty used and helpful multiple steps, decisions, loops, memory or multiple agent.


# Core Components of LangGraph:---
# 1. State:- store informations
# 2. Node:- Perform tasks
# 3. Edges:- connect tasks

# --> State is a shared structure that stores information throughtout the execution of a a graph
# --> Node is a python functions that perform a particular tasks.
# --> An Edge defines the conection b/t nodes and determines the next step in the workflow
