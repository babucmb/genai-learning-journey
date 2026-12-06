# Project Name: LLM powered Voice/Chat Assistant By Calling API
# Use the LLMs
# Calling LLM with API
# Building frintend using Streamlit
# Text to Voice conversion
# Voice to text conversion
# Use the Groq platform

import streamlit as st
import os  # help to get api key
import time  # to put the timer for waiting
import pyttsx3    # text to speech
import speech_recognition as sr  # speech to text
from groq import Groq    # help to connect with LLM
from dotenv import load_dotenv  # help to load the api key

# loading the API key
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")



# configure the front page of our applicaiton
st.set_page_config(page_title = "SIRI", layout = "wide")

recognizer = sr.Recognizer()

# This function will help to capture voice and convert to text
def listen_to_speech():
    try:
        with sr.Microphone() as source: # activating the Microphone
            recognizer.adjust_for_ambient_noise(source, duration = 1)  # reducing the noise for starting 1 second
            audio = recognizer.listen(source, phrase_time_limit = 10) # capturing the user input voice for 10 seconds

        text = recognizer.recognize_google(audio)  # converting audio to text
        return text.lower()    # return the input text in lower case
    except sr.UnknownValueError:
        return "Sorry, I didnot catch you"
    except sr.RequestError:
        return "Speech service not working properly"
    except Exception as e:                             # in case of just any other error
        return f"Error: {e}"

#intialize the LLM
client = Groq(api_key = GROQ_API_KEY)
MODEL = "openai/gpt-oss-120b"

def get_ai_response(chat):
    try:
        response = client.chat.completions.create(
            model = MODEL,
            messages = chat,
            temperature = 0.7  # to set the creativity/hallucination level of LLM
        )
        result = response.choices[0].message.content  # just getting final reply
        return result.strip()
    except Exception as e:
        return f"Error occur in getting LLM : {e}"

# intitalize the text to speech engine
# This engine will help to convert text to speech
def get_tts_engine():
    try:
        engine = pyttsx3.init()
        return engine
    except Exception as e:
        st.error("Failed to initialize the Text to Speech engine : {e}")
        return None

def speak(text, voice_gender = "girl"):
    try:
        engine = get_tts_engine()
        if engine is None:
            return

        # Choose the voice
        voices = engine.getProperty('voices')  # engine will return supported voices
        if voices:
            if voice_gender == 'boy':
                for v in voices:
                    if "male" in v.name.lower():
                        engine.setProperty('voice', v.id)   # set the engine in boy voice
                        break
            else:
                for v in voices:
                    if "female" in v.name.lower() or "zira" in v.name.lower():
                        engine.setProperty('voice', v.id)   # set the engine to girl voice
                        break

        # setting speed of speech
        engine.setProperty('rate', 150)

        # setting the volume
        engine.setProperty('volume', 0.8)

        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        st.error(f"TTS Error : {e}")




# main function to write the code
def main():
    st.title("LLM powered Voice_Chat Assistant")
    st.markdown("---")

    # intitalize session state for chat
    # chat history is used for storing complete history of chat with LLM
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [ {"role" : "system", "content" : "You are helpful voice and chat assistant. Reply in just one line"} ]

    # intializing a message list : will be used to display message on screen
    if "messages" not in st.session_state:
        st.session_state.messages = []

    with st.sidebar:  # creating the sidebar for pannel of controls
        st.header("Controls")  # heading of sidebar
        tts_enabled = st.checkbox("Enable Text to speech", value = True)  # enable it if you want converation by voice

        # control to select the gender of voice
        voice_gender = st.selectbox("voice gender", options = ["girl", "boy"])

        if st.button("Start Conversation"):
            # tast-1 : Capture the user voice 
            # task-2 : convert the user voice to text
            with st.spinner("Listening..."):
                user_input = listen_to_speech()

                # lets store this user input into messages list and chat_history
                if user_input:
                    # messages list is used to display user/system/llm message on screen
                    st.session_state.messages.append({"role" : "user", "content" : user_input}) 

                    # chat_history will be used to send the user query to LLM
                    st.session_state.chat_history.append({"role" : "user", "content" : user_input})

                    # task-3 : send the user text message to LLM
                    # task-4 : LLM will process the user text and reply in text format
                    with st.spinner("Thinking...."):
                        ai_response = get_ai_response(st.session_state.chat_history)

                        # store this ar response in the messages & chat_history

                        # messages list is used to display user/system/llm message on screen
                        st.session_state.messages.append({"role" : "assistant", "content" : ai_response}) 
                        
                        # chat_history will be used to send the user query to LLM
                        st.session_state.chat_history.append({"role" : "assistant", "content" : ai_response})

                        # task-5 : Convert the LLM text reply to voice
                        if tts_enabled:
                            speak(ai_response, voice_gender)

                        st.rerun()
    
        st.markdown("---")    

        st.subheader("Text Input Pannel")

        user_text = st.text_input("Type your query")
        if st.button("Pumpu"):
            # messages list is used to display user/system/llm message on screen
            st.session_state.messages.append({"role" : "user", "content" : user_text}) 
            
            # chat_history will be used to send the user query to LLM
            st.session_state.chat_history.append({"role" : "user", "content" : user_text})

            with st.spinner("Thinking...."):
                ai_response = get_ai_response(st.session_state.chat_history)
            
                # store this ar response in the messages & chat_history
            
                # messages list is used to display user/system/llm message on screen
                st.session_state.messages.append({"role" : "assistant", "content" : ai_response}) 
                                    
                # chat_history will be used to send the user query to LLM
                st.session_state.chat_history.append({"role" : "assistant", "content" : ai_response})
            
                # task-5 : Convert the LLM text reply to voice
                if tts_enabled:
                    speak(ai_response, voice_gender)
            
                st.rerun()

        st.markdown("---")
        if st.button("Clear the Conversation"):
            st.session_state.messages = []
            st.rerun()


    st.subheader("CONVERSATION")
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            with st.chat_message("user"):
                st.write(msg['content'])
        else:
            if msg["role"] == "assistant":
                with st.chat_message("assistant"):
                    st.write(msg["content"])

    if not st.session_state.messages:
        st.info("Welcome to Baby Siri. Click on  Start conversion")

    st.markdown("---")
    st.markdown(
        """
            <div style  = 'text-align : center'> Copywrite @ Puneet Kansal </div>
        """,
        unsafe_allow_html = True
    )



# telling to python, this file have the main() function
if __name__ == "__main__":
    main()
