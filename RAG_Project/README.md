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
```

---

## Repository Structure

```text
.
├── main.py                  # Streamlit UI, URL sidebar inputs, progress status & query box
├── rag.py                   # Core RAG pipeline: init, URL loading, chunking, Chroma, prompt
├── .env                     # API keys (e.g., GROQ_API_KEY) — do not commit
└── resources/
    └── vectorstore/         # Persistent ChromaDB storage directory
```

---

## End-to-End Execution Flow (Streamlit + Generator Pipeline)

Streamlit reruns `main.py` top-to-bottom on user interactions, so the app splits work into **ingestion** and **querying**:

1. **Sidebar URL capture (`main.py`):** Reads `url1`, `url2`, `url3` from `st.sidebar.text_input`, filters blank strings with `[url for url in (url1, url2, url3) if url.strip()]`, and reserves a single status slot via `placeholder = st.empty()`.
2. **Streaming ingestion via `yield` (`rag.py`):** `process_urls(urls)` is a Python **generator**. Each `yield` pauses execution and hands a status string back to `for status in process_urls(urls): placeholder.text(status)` so the UI updates live without blocking until completion:
   - Initializes `llm` and `vectore_store` once (guarded by module globals).
   - Loads web pages using `UnstructuredURLLoader(urls=urls)`.
   - Splits documents into chunks with `RecursiveCharacterTextSplitter`.
   - Assigns a UUID (`str(uuid4())`) per chunk and calls `vectore_store.add_documents(docs, ids=ids)`.
3. **Query-time retrieval (`main.py` -> `rag.py`):** When `query` is entered, `generate_answer(query)`:
   - Checks `vectore_store` (note the bug in [Known Bugs & Improvements](#known-bugs--improvements)).
   - Builds a retriever via `vectore_store.as_retriever()` and calls `.invoke(query)`.
   - Concatenates retrieved `doc.page_content` strings with `"\n\n"`.
   - Injects `{query}` and `{total_content}` into a strict grounding prompt.
   - Calls `llm.invoke(prompt)` and returns `.content.strip()`.

---

## Core Components & What Each Does

* **Frontend (`main.py`)**
  * Renders **ADHI AI**, 3 sidebar URL inputs, **Process URL's** button, `st.empty()` status placeholder, and query input.
* **Environment Loader (`python-dotenv`)**
  * Loads `GROQ_API_KEY` (and any other secrets) from `.env` before initializing clients.
* **Document Loader (`UnstructuredURLLoader`)**
  * Fetches and extracts text from web URLs into LangChain `Document` objects.
* **Text Splitter (`RecursiveCharacterTextSplitter`)**
  * Breaks long scraped pages into overlapping 1,000-character chunks.
* **Embedding Model (`HuggingFaceEmbeddings` -> `sentence-transformers/all-MiniLM-L6-v2`)**
  * Encodes chunks and queries into dense vectors locally.
* **Vector Database (`langchain_chroma.Chroma`)**
  * Stores embeddings, chunk text, IDs, and metadata under `resources/vectorstore` in collection `web_assistant` (analogous to a table in an RDBMS).
* **Generator LLM (`ChatGroq` -> `openai/gpt-oss-120b`)**
  * Synthesizes the final response from the retrieved context (`temperature=0.7`, `max_tokens=1000`).

---

## Vectors, Embeddings & Similarity Search

* **What is a vector (embedding)?** A fixed-length array of floating-point numbers representing semantic meaning in continuous space. Texts with similar meaning sit closer together; unrelated texts are farther apart.
* **How vectors are formed here:** `sentence-transformers/all-MiniLM-L6-v2` (384-dimensional MiniLM bi-encoder) maps both each stored chunk and the incoming user `query` into the same embedding space.
* **Why the same model must be used at ingest and query time:** Mixing embedding models changes coordinate geometry, making nearest-neighbor retrieval meaningless.
* **How retrieval works:** `Chroma` indexes the chunk vectors and computes similarity (commonly cosine similarity or L2 distance depending on collection config) against the query vector to return the top-`k` most relevant chunks.

---

## Chunking Strategies (What We Used vs. Alternatives)

**What this project uses:** `RecursiveCharacterTextSplitter` with `chunk_size=1000`, `chunk_overlap=100`, and `separators=["\n\n", "\n", ".", " "]`. It tries paragraph breaks first, then newlines, sentence boundaries, and finally spaces so splits rarely cut mid-thought, while the 100-character overlap preserves context across boundaries.

| Strategy | How It Works | Best For | Trade-offs |
| :--- | :--- | :--- | :--- |
| **Recursive Character (Current)** | Hierarchical fallback on separators (`\n\n`, `\n`, `.`, `" "`) up to `chunk_size` | General web pages, articles, mixed prose | Can still split tables/code blocks awkwardly |
| **Fixed-Size Character / Token** | Hard slices every `N` chars/tokens | Uniform latency, simple baselines | Breaks sentences and semantic units |
| **Semantic Chunking** | Splits where embedding similarity between sentences drops | Topic-dense essays or transcripts | Slower ingestion; extra embedding calls |
| **Document / Structure-Aware** | Splits by HTML headers, Markdown headings, AST, or Markdown tables | Docs, API specs, scraped portals | Requires format-specific parsers |
| **Parent-Document / Small-to-Big** | Embeds small chunks for precision; retrieves parent section for LLM | Legal/technical docs needing surrounding context | Higher storage & orchestration complexity |

---

## LLM Integration, Grounding & Memory

* **LLM integration:** Context is stuffed directly into the prompt (`## Retrieved Document Context:\n{total_content}`), and the prompt enforces five guardrails: document-only grounding, anti-hallucination rules, concise length (1–2 sentences), Hyderabad Tenglish tone, and an explicit fallback (`"Telugu-friendly expression, I don't know mawa. Ee information document lo ledu."`).
* **Memory types (important distinction):**
  * **Conversation / Short-Term Chat Memory:** **None.** Every call to `generate_answer(query)` sends only the current query and retrieved chunks—follow-ups like *"explain that second point"* lack prior turn history.
  * **External / Vector Memory (Semantic Long-Term Knowledge):** **ChromaDB** (`./resources/vectorstore`), storing URL-derived chunks across runs—though `reset_collection()` in `initialize_components()` wipes previous data on re-init.
  * **Episodic / User Profile Memory:** **None** in this codebase.

---

## Setup & Running Locally

```bash
pip install -U streamlit python-dotenv langchain-community langchain-text-splitters langchain-groq langchain-chroma langchain-huggingface unstructured
```

Create `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Run:

```bash
streamlit run main.py
```

---

## Known Bugs & Improvements

1. **Truthiness check on `vectore_store` (`rag.py`):** `if not vectore_store:` checks object truthiness rather than `is None` (and doesn't check if the collection is empty).
2. **Destructive reset on init (`rag.py`):** Calling `vectore_store.reset_collection()` inside `initialize_components()` clears persisted data whenever the store is initialized.
3. **Comment vs. code mismatch (`rag.py`):** `max_tokens=1000` is set in code, while the inline comment says `100 tokens`.
4. **Prompt vs. response mismatch (`rag.py`):** The fallback template literally says `"Telugu-friendly expression, I don't know mawa..."` instead of a concrete Telugu/Tenglish phrase, and `temperature=0.7` is slightly high for strict extractive QA (`0.0–0.2` is usually safer).
5. **No citations or `st.session_state`:** Store processed URLs/ready state in `st.session_state`, pass `search_kwargs={"k": ...}` to `as_retriever()`, and surface source URLs alongside answers.

---

## Resume Bullets (Entry-Level AI / GenAI Engineer)

* Built **ADHI AI**, a Streamlit-based RAG web assistant using LangChain, `UnstructuredURLLoader`, `RecursiveCharacterTextSplitter` (1,000-char chunks, 100-char overlap), local `all-MiniLM-L6-v2` embeddings, persistent ChromaDB, and Groq-hosted `openai/gpt-oss-120b`.
* Implemented streaming ingestion progress via Python generators (`yield`) and prompt-level grounding rules with explicit out-of-context fallback handling.
* Audited stateless retrieval behavior and identified persistence/reset edge cases (`reset_collection()`, retriever `k` tuning, source citations, and optional chat memory).

---

## Interview Question Bank & Strong Answers

1. **Why RAG instead of fine-tuning for a website Q&A assistant?**
   * *Answer:* Website content changes frequently. RAG updates knowledge by re-ingesting URLs into ChromaDB without retraining weights, preserves source traceability, and avoids baking ephemeral facts into model parameters.
2. **How does `RecursiveCharacterTextSplitter` work, and why use `chunk_overlap=100`?**
   * *Answer:* It tries semantic boundaries in order (`\n\n`, `\n`, `.`, `" "`) so chunks stay coherent. Overlap prevents losing context when an answer spans a chunk boundary—at the cost of slightly higher storage and duplicate retrieval.
3. **Why did you pick `all-MiniLM-L6-v2` for embeddings?**
   * *Answer:* It runs locally with low latency and memory footprint, giving a strong cost/speed baseline for prototyping without per-token embedding API charges.
4. **Does your app have conversational memory? How would you add it?**
   * *Answer:* No—`generate_answer` is stateless per query. To support follow-ups safely, I'd keep a bounded `st.session_state.messages` history, rewrite follow-up queries into standalone search queries before retrieval, and still ground answers in retrieved chunks.
5. **How do you prevent hallucinations when retrieval returns weak matches?**
   * *Answer:* Lower `temperature` (e.g., `0.0–0.2`), enforce a strict context-only prompt with a fallback phrase, return top chunks with similarity scores/thresholds so low-relevance hits can abstain, and display source URLs for verification.
6. **What happens if two URLs have chunks with the same ID, or if the app restarts?**
   * *Answer:* `uuid4()` prevents ID collisions on insert, while Chroma persists to `resources/vectorstore`. However, `reset_collection()` in `initialize_components()` is a real bug in this draft because it wipes existing vectors on initialization.
7. **How would you scale this from 3 URLs to 10,000 pages?**
   * *Answer:* Move ingestion off the Streamlit thread into a background worker/queue, deduplicate via content hashes (skip unchanged pages), add URL/domain metadata filters, tune `k` and hybrid/reranked retrieval, and swap local single-node setup for a managed vector index if concurrency demands it.
