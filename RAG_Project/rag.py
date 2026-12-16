# libraries
from uuid import uuid4   # assign unique id too each chunk of data
from dotenv import load_dotenv
from pathlib import Path
from langchain_community.document_loaders import UnstructuredURLLoader  # helps to load the data
from langchain_text_splitters import RecursiveCharacterTextSplitter  # used for chunking
from langchain_groq import ChatGroq
from langchain_chroma import Chroma
from langchain_huggingface.embeddings import HuggingFaceEmbeddings


# intialization (LLM, Vector DB)
load_dotenv()  # Load the API key from the .env file

CHUNK_SIZE=1000  # each chunck size will be 1000 characters
EMBEDDING_MODEL="sentence-transformers/all-MiniLM-L6-v2"  # convert  the text to vectors

# Creating resources folder then vectorestore subfolder  inside the CWD
VECTORSTORE_DIR= Path(__file__).parent/"resources"/"vectorstore"
COLLECTION_NAME="web_assistant"
llm=None
vectore_store=None

# initialize the LLM & Vectore DataBase
def initialize_components():
    global llm,vectore_store
    if llm is None:
        llm=ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=1000  # generate max 100 tokens for each query

        )
    if vectore_store is None:
        embeddings=HuggingFaceEmbeddings(
            model_name= EMBEDDING_MODEL,
            model_kwargs= {"trust_remote_code":True}    # Mark this library as trusted
        )

        # initialize the Vector DataBase
        vectore_store=Chroma(
            collection_name=COLLECTION_NAME,  # Collections are just like table in mysql
            embedding_function= embeddings,   # converting words to vectors
            persist_directory=str(VECTORSTORE_DIR)  # Keep the data in the system even app is closed
            # Keep the data in the system even app is closed

        )





# This will handle to process the data
# 1. Retrive the unstructure data from the website
# 2. chunk the data
# 3. embedding :- convert to vectore
# 4. store the embedded vectore data in the chromadb


def process_urls(urls):
    # yield is similar to return statement in python
    # yield start execution of function from the same place where it left/return
    # Once "Return" from function, you need to start from the staring itself
    yield "initializie the components Mawa....,"   # to show the progress message on screen
    initialize_components()  # LLM & Vectore DB is initialize

    yield "Loading Data from Web URl's Mawa's...."
    loader=UnstructuredURLLoader(urls=urls)  # Created the object to load the data
    documents=loader.load()  # loaded data will store in the documents

    yield "Nikosam Chunking Chesthunna Mawa..."
    splitter=RecursiveCharacterTextSplitter(
        # separators :- \n\n :-paragrapg, \n:- new line, ".":- end of setence, " ":- word
        separators=["\n\n","\n","."," "],
        chunk_size=CHUNK_SIZE,
        chunk_overlap=100
    )
    docs= splitter.split_documents(documents)

    # Stroing the data into the Vector DataBase(ChromaDB)
    # created a unique ID for every chunck using list compresention
    # Nummber of unique id= number of chunks in docs
    ids=[str(uuid4()) for i in range(len(docs))]
    vectore_store.add_documents(docs, ids=ids)

    yield "Data Store Sucessfully in the ChromaDb Mawa... just a way of user query mawa."




def generate_answer(query):
    pass