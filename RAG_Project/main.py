# Project Name:-- Website Assisant using RAG

# in this project, metion the URL of any websites,
# this project will help to answers any questions related to that web link.

import streamlit as st
from rag import process_urls  # importing the process_urls() function from user defined rag module
from rag import generate_answer

st.title("ADHI AI")
st.subheader("Adhi is here to help you Mawa....,")
url1=st.sidebar.text_input("webpage-1 Link")
url2=st.sidebar.text_input("webpage-2 Link")
url3=st.sidebar.text_input("webpage-3 Link")

process_url_button =st.sidebar.button("Process URL's")

placeholder=st.empty()   #  reserve some space on the page to write the content


# click button to start processing URL's
if process_url_button:
    urls=[url for url in (url1, url2, url3) if url.strip()]   # storing URLS in a list together

    # process the URL'S
    # Here process_urls() function will process the data on the given url

    for status in process_urls(urls):
        placeholder.text(status)
query =st.text_input("Enter you Query", key="user_query")

# 1. Based upon questions extract the data from chromadb
# 2. Send the data and question to LLM for Processing
# 3. Show the final result

if query:
    answer=generate_answer(query)

    st.subheader("Answers for your Question Mawa...")
    st.write(answer)