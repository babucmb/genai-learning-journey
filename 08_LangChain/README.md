# LangChain Complete Guide & Interview Handbook (`README.md`)

A single, copy-paste reference covering **LangChain** from fundamentals to mid-level architecture: what it is, how it works internally, provider integrations (OpenAI, Groq, Anthropic, local/open models), variables and LCEL primitives, practical RAG/PDF/embedding/vector-store pipelines, agents, real-world applications, and fresher-to-mid-level interview answers.

---

## Table of Contents

1. [What Is LangChain?](#1-what-is-langchain)
2. [Ecosystem & Architecture (2026 Reality)](#2-ecosystem--architecture-2026-reality)
3. [How LangChain Works Under the Hood](#3-how-langchain-works-under-the-hood)
4. [Core Building Blocks & Variables](#4-core-building-blocks--variables)
5. [Installation & Environment Setup](#5-installation--environment-setup)
6. [Practical Examples (Copy & Run)](#6-practical-examples-copy--run)
   - [6.1 Small Chain (LCEL)](#61-small-chain-lcel)
   - [6.2 Structured Output with Pydantic](#62-structured-output-with-pydantic)
   - [6.3 PDF Loading, Chunking, Embeddings & Vector Store (RAG)](#63-pdf-loading-chunking-embeddings--vector-store-rag)
   - [6.4 Tools & Agentic Workflow](#64-tools--agentic-workflow)
   - [6.5 Streaming, Batching & Retry/Fallback](#65-streaming-batching--retryfallback)
7. [Common Applications & Patterns](#7-common-applications--patterns)
8. [Interview Cheat Sheet: Fresher to Mid-Level](#8-interview-cheat-sheet-fresher-to-mid-level)
9. [Production Pitfalls & Debugging Checklist](#9-production-pitfalls--debugging-checklist)

---

## 1. What Is LangChain?

**LangChain** is an open-source orchestration framework for building LLM-powered applications that need **context, structure, external data, and tool execution** rather than a single raw prompt call.

Instead of hardcoding provider-specific SDK calls everywhere, LangChain standardizes:
- **Model interfaces** (swap OpenAI, Groq, Anthropic, Gemini, or local models with minimal code changes)
- **Prompting & message formatting** (system, human, AI, tool messages)
- **Composition** (chaining retrieval, formatting, generation, parsing, and retries)
- **Data ingestion & retrieval** (loaders, splitters, embeddings, vector stores, retrievers)
- **Tool calling & agents** (letting models invoke APIs, SQL, search, or Python functions)

---

## 2. Ecosystem & Architecture (2026 Reality)

| Layer / Package | Role | Notes |
| :--- | :--- | :--- |
| `langchain-core` | Base interfaces, `Messages`, `Prompts`, `Runnables` (LCEL), output schemas | Keep core logic pinned to this layer |
| `langchain` | Higher-level orchestration & agent helpers | Prefer over legacy `LLMChain` / `AgentExecutor` |
| Provider packages | `langchain-openai`, `langchain-groq`, `langchain-anthropic`, etc. | Dedicated integrations for chat & embedding models |
| `langchain-community` | Legacy third-party integrations | Archived/sunset in 2026—avoid for new projects; migrate to dedicated packages |
| **LangGraph** | Stateful, cyclic agent graphs, human-in-the-loop, checkpointing | Standard choice for multi-step/branching agents |
| **LangSmith** | Tracing, prompt management, datasets, evals, latency/token monitoring | Essential for debugging RAG & tool loops |

---

## 3. How LangChain Works Under the Hood

At runtime, most pipelines follow one of two execution models:

1. **Deterministic DAG / Pipeline (LCEL):**
   `Input -> PromptTemplate / Messages -> ChatModel -> Parser / Tool -> Output`
   Supports `.invoke()`, `.batch()`, `.stream()`, `.astream()`, async execution, fallbacks, and config propagation.
2. **Agentic Loop (Model + Tools + State):**
   `Input -> ChatModel -> (Optional Tool Calls) -> Execute Tools -> Append ToolMessages -> ChatModel -> Final Answer`

---

## 4. Core Building Blocks & Variables

### A. Variable Types You Will Work With
- **Prompt / Template Variables:** `{question}`, `{context}`, `{format_instructions}` injected at runtime.
- **Message / Role Variables:** `SystemMessage` (rules), `HumanMessage` (user turn), `AIMessage` (model turn + `tool_calls`), `ToolMessage` (tool output tied to `tool_call_id`).
- **LCEL Flow / State Dictionaries:** Input dicts (`{"question": ...}`), intermediate dicts passed via `RunnableParallel` / `RunnablePassthrough.assign(...)`.
- **Runtime / Config Variables:** `RunnableConfig` (`configurable={"thread_id": ...}`, `callbacks`, `tags`, `metadata`, `max_concurrency`).
- **Document & Metadata Variables:** `Document(page_content="...", metadata={"source": "file.pdf", "page": 1})`.

### B. Key Abstractions
- **Chat Models vs LLMs:** Chat models take/return structured message lists (standard today); legacy LLMs take/return raw strings.
- **Embeddings:** Convert text chunks into dense vectors for semantic similarity search.
- **Vector Stores & Retrievers:** Index vectors (FAISS, Chroma, pgvector, Qdrant, Pinecone) and expose a `Retriever` interface (`invoke(query) -> list[Document]`).
- **Structured Outputs / Parsers:** Enforce JSON/Pydantic schemas so downstream code doesn't break on free-text replies.

---

## 5. Installation & Environment Setup

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

pip install -U langchain langchain-core langchain-openai langchain-groq pydantic pypdf faiss-cpu python-dotenv
