# ADHI AI — Website Assistant Using RAG (Retrieval-Augmented Generation)

A **Streamlit + LangChain + ChromaDB + Groq** Retrieval-Augmented Generation (RAG) web assistant that ingests up to three URLs, chunks and embeds their content into a persistent vector store, retrieves relevant passages for a user query, and generates grounded, Tenglish ("Mawa") answers.

> **Honest code audit note (great for interviews):** This project implements **stateless per-query RAG**, not conversational memory. Also note a few bugs in the current `rag.py` and `main.py` files—see [Known Bugs & Improvements](#known-bugs--improvements) before pushing to production or live demos.

---

## Table of Contents

1. [Project Overview & Architecture](#project-overview--architecture)
2. [Repository Structure](#repository-structure)
3. [End-to-End Execution Flow (Streamlit + Generator Pipeline)](#end-to-end-execution-flow-streamlit--generator-pipeline)
4. [Core Components & What Each Does](#core-components--what-each-does)
5. [Vectors, Embeddings & Similarity Search](#vectors-embeddings--similarity-search)
6. [Chunking Strategies (What We Used vs. Alternatives)](#chunking-strategies-what-we-used-vs-alternatives)
7. [LLM Integration, Grounding & Memory](#llm-integration-grounding--memory)
8. [Setup & Running Locally](#setup--running-locally)
9. [Known Bugs & Improvements](#known-bugs--improvements)
10. [Resume Bullets (Entry-Level AI / GenAI Engineer)](#resume-bullets-entry-level-ai--genai-engineer)
11. [Interview Question Bank & Strong Answers](#interview-question-bank--strong-answers)

---

## Project Overview & Architecture

**RAG (Retrieval-Augmented Generation)** reduces LLM hallucinations by fetching domain-specific context from an external knowledge base at query time instead of relying solely on parametric weights.

```text
                        ┌──────────────────────┐
                        │  Streamlit UI        │
                        │  (main.py / ADHI AI) │
                        └───────┬──────┬───────┘
          Process URLs (1-3)    │      │  User Query
                                ▼      ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │                        INGESTION PIPELINE                           │
  │                                                                     │
  │  URLs ─► UnstructuredURLLoader ─► RecursiveCharacterTextSplitter  │
  │            (raw HTML/text)          (1000 chars, 100 overlap)       │
  │                                               │                     │
  │                                               ▼                     │
  │                                     uuid4() per chunk               │
  │                                               │                     │
  │          HuggingFaceEmbeddings (all-MiniLM-L6-v2, 384-dim)          │
  │                                               │                     │
  │                                               ▼                     │
  │                    Chroma Vector DB (./resources/vectorstore)       │
  │                    Collection: "web_assistant"                      │
  └───────────────────────────────────────────────┬─────────────────────┘
                                                  │
                                      RETRIEVAL & GENERATION
                                                  │
                                                  ▼
                         vectore_store.as_retriever().invoke(query)
                                                  │
                                                  ▼
                        Join top-k chunks ("\n\n") + Grounded Prompt
                                                  │
                                                  ▼
                       ChatGroq (openai/gpt-oss-120b, temp=0.7)
                                                  │
                                                  ▼
                         Tenglish Grounded Answer ─► Streamlit UI
