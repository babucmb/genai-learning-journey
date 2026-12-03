# Project name : LLM Powered Voice_chat Assistant
# Use the LLMs
# Calling LLM with API
# Building frontend using streamlit
# Text to Voice Conversion
# Voice to Text Conversion
# Use the Groq platform

import streamlit as st
import os  # help to get api key
import time  # to put the timer for waiting
import pyttsx3   # text to speech conversion
import speech_recognition as sr  # speech to text
from groq import Groq   # help to connect with LLM
from dotenv import load_dotenv   # help to load the api key

# loding api key
load_dotenv()
GROQ_API_KEY=os.getenv("GROQ_API_KEY")

# configure the front page of our application
st.set_page_config(page_title = "SIRI", layout = "wide")

recognizer = sr.Recognizer()  # creating the object of speech recognition

# This function will help to capture voice and convert to text
def listed_to_speech():
    try:
        with sr.Microphone() as source:  # activating the Microphone
            recognizer.adjust_for_ambient_noise(source, duration = 1)  # reducing the noise for starting 1 second
            audio = recognizer.listen(source, phrase_time_limit = 10)  # capturing the user input voice for 10 seconds
            
        text = recognizer.recognize_google(audio)  # converting audio to text 
        return text.lower()          # return the input text in lower case 
    except sr.UnknownValueError:
        return "Sorry, I didnot catch you"
    except sr.RequestError:
        return "Speech service not working properly"
    except Exception as e:              # in case of just any other error
        return f"Error: {e}"

# main function to write the code
def main():
    st.title("LLM powered Voice_chat Assistant")
    st.markdown("---")
    
    # Initialize session state for chat
    # chat history is used for storing complete history of chat with LLM
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [{"role": "system", "content": "You are a helpful voice and chat assistant. Reply in just one line."}]
        
    # initialize a message list : will be used to display message on screen
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
    with st.sidebar:    # creating the sidebar for pannel of controls
        st.header("Controls")   # heading if sidebar
        tts_enabled = st.checkbox("Enable Text to Speech", value = True)   # enable it if you want convertion by voice
        
        # control to select the gender of voice
        voice_gender = st.selectbox("Voice gender", options = ["Girl", "Boy"])
        
        if st.button("Start Conversation"):
            # task-1 : Capture the user voice
            # task-2 : Convert the user voice to text
            with st.spinner("Listening..."):
                user_input = listen_to_speech()
                
                # lets store this user input into messages list and chat_history 
                if user_input:
                    # messages list is used to display user/system/LLM  messages on screen
                    st.session_state.messages.append({"role": "user", "content": user_input}) 
                    
                    # chat history will be used to send the user query to LLM
                    st.session_state.chat_history.append({"role": "user", "content": user_input})
                
                    # task-3 : send the user text message to LLM

            # task-4 : LLM will process the user text and reply in text format
            # task-5 : Convert the LLM text reply to voice

# telling to python, this file have the main() function
if __name__ == "__main__":
    main()