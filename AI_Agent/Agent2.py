# Building Agent using Langchain

# Libraries
import os
import base64
from dotenv import load_dotenv
import requests
import streamlit as st
from langchain_groq import ChatGroq  # langchain will help to connect with groq
from langchain_core.tools import tool  # used to define which is the tool in the code
from langchain.agents import create_agent  # This functions will help to create the agent

#import streamlit as st

def get_base64_image(image_filename):
    # Builds the exact path relative to Agent2.py so it never fails to find the file
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, image_filename)
    with open(file_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

def set_animated_bg(weather_type="clear"):
    # Map each weather state to your local image filename
    files = {
        "clear": "Cool.jpg",
        "rain": "Cool.jpg",
        "cloudy": "Cool.jpg",
    }
    selected_file = files.get(weather_type, "Cool.jpg")
    
    # Detect png vs jpg automatically
    ext = "png" if selected_file.lower().endswith(".png") else "jpeg"
    img_base64 = get_base64_image(selected_file)

    st.markdown(
        f"""
        <style>
        .stApp, [data-testid="stAppViewContainer"] {{
            background-image: linear-gradient(rgba(0, 0, 0, 0.50), rgba(0, 0, 0, 0.50)),
                              url("data:image/{ext};base64,{img_base64}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        [data-testid="stHeader"] {{
            background-color: rgba(0, 0, 0, 0);
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Set initial background
set_animated_bg("clear")


load_dotenv()
llm=ChatGroq(
            model="openai/gpt-oss-120b",
            api_key=os.environ["GROQ_API_KEY"]
)
st.title(":green[Weather Agent]")
st.subheader("Using Langchain")
city=st.text_input("Enter the City Name")

# doc string:  to inform the agent what is the use of this particular tool
@tool   # this decorator defining this function as a agent tools
def get_weather(city):
    """Get the current weather for a city """
    url=f"https://wttr.in/{city}?format=j1"
    data=requests.get(url).json()
    data1=data["current_condition"][0]
    updated_data=f"""
                    Temperature:{data1["temp_C"]}
                    Humidity:{data1["humidity"]}
                    Visibility:{data1["visibility"]}
                    WindSpeed:{data1["windspeedKmph"]}


"""
    return updated_data


# creating agent using langchain
agent=create_agent(
                model=llm,
                tools=[get_weather],
                system_prompt="You are a helpful weather analyzer Assistant. Use the available tool to reply the weatther report"


)

if st.button("Get Weather") and city:
    response=agent.invoke({  # calling the agent, this agent further will call the llm and tool
        "messages" :[
            {
                "role": "user",
                "content": f"Tell me about today weather condition for this {city}. Use the available tool"
            }
        ]

    })
    st.write(response["messages"][-1].content)