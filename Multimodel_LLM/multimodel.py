# Multimodal LLM Implementation
# a model/LLM which can process all text, image, audio, video, and other modalities
# eg:- Gemini is a  multimodel LLM which can process all modalities
# Libraries
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# loading the environment variables from .env file
load_dotenv()


# instialize the google gemini model
model=ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.2
)

# Building forentend using streamlit
st.title("Multimodal LLM Implementation")

st.subheader("This is a multimodal LLM which can process all modalities like text, image, audio, video, and other modalities")
option=st.selectbox("Choose the input data type",["Text","Image","Audio","Video"])

# Process th text data
if option == "Text":
    text_input=st.text_area("Enter your Query here")
    if st.button("Press"):
        response=model.invoke(text_input)
        st.write(response.content)

# Process the image data
elif option == "Image":
    image_input=st.file_uploader("Upload your image here",type=["jpg","jpeg","png"])
    question=st.text_area("Enter your Query here")
    if st.button("Press"):
        image_bytes=image_input.read() # reading the image bytes format

        # compose message to pass to LLM 
        # Message consist of questions and image bytes

        message=[
        {
            
            "type":"text",
            "text":question
        },
        {
            "type": "image_url",
            "image_url": (
                f"data:{image_input.type};"
                f"base64,"
                f"{__import__('base64').b64encode(image_bytes).decode()}"
            )
        }
        ]

        response=model.invoke([{"role": "user", "content": message}])
        st.write(response.content)

# lets process the audio data
elif option == "Audio":
    audio_input=st.file_uploader("Upload your audio here",type=["mp3","wav","m4a"])
    question=st.text_area("Enter your Query here")
    if st.button("Press") and audio_input:
        #audio_bytes=audio_input.read() # reading the audio bytes format
        st.audio_input(audio_input)
        # compose message to pass to LLM 
        # Message consist of questions and audio bytes

        message=[
        {
            
            "type":"text",
            "text":question
        },
        {
            "type": "media", # audio is a media type
            "mime_type":audio_input.type,
            "data": __import__('base64').b64encode(audio_input.getvalue()).decode()
        }
        ]

        response=model.invoke([{"role": "user", "content": message}])
        st.write(response.content[0]["text"]) 
# process the video data

elif option == "Video":
    video_input=st.file_uploader("Upload your video here",type=["mp4","mov","avi"])
    question=st.text_area("Enter your Query here")
    if st.button("Press") and video_input:
        #video_bytes=video_input.read() # reading the video bytes format
        st.video(video_input)
        # compose message to pass to LLM 
        # Message consist of questions and video bytes

        message=[
        {
            
            "type":"text",
            "text":question
        },
        {
            "type": "media", # video is a media type
            "mime_type":video_input.type,
            "data": __import__('base64').b64encode(video_input.getvalue()).decode()
        }
        ]

        response=model.invoke([{"role": "user", "content": message}])
        st.write(response.content[0]["text"])