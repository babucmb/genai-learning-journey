# Vector Database (ChromaDB) Lab — In-Memory, Persistent, Sentence Transformers & LangChain

Hands-on Python notebooks demonstrating vector database fundamentals with **ChromaDB** (`1.5.9`), local embeddings via **Sentence Transformers** (`all-MiniLM-L6-v2`), and metadata-backed retrieval using **LangChain** (`langchain-chroma`, `langchain-huggingface`) on Python `3.11.9` (Windows).

---

## Overview

This repository/lab covers four progressive workflows:

1. **In-Memory ChromaDB CRUD & Semantic Query** (`chromadb.Client()`): Creating collections, inserting/updating/deleting documents, counting records, and running similarity queries.
2. **Persistent ChromaDB** (`chromadb.PersistentClient(path="./Ds20_dataset")`): Storing collections on disk so vectors and documents survive kernel restarts.
3. **ChromaDB + Sentence Transformers**: Precomputing embeddings locally with `SentenceTransformer("all-MiniLM-L6-v2")` and passing them explicitly to `collection.add(...)`.
4. **ChromaDB + LangChain**: Wrapping `HuggingFaceEmbeddings` and `Chroma` (`persist_directory="./NewDB_DS20"`) with structured `Document` objects and `metadata` filtering/inspection.

---

## Environment & Dependencies

Verified package versions from the notebook runs:

- **Python**: `3.11.9`
- **Vector DB**: `chromadb==1.5.9`
- **Embeddings**: `sentence-transformers==6.3.0`, `transformers==5.27.0`, `torch==2.15.0`
- **LangChain**: `langchain==1.5.2`, `langchain-chroma==1.2.0`, `langchain-huggingface==1.3.0`

### Installation

```bash
pip install chromadb sentence-transformers langchain langchain-chroma langchain-huggingface
