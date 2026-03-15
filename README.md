# LangGraphSample

A minimal **Retrieval-Augmented Generation (RAG)** API built with [LangGraph](https://github.com/langchain-ai/langgraph), [LangChain](https://github.com/langchain-ai/langchain), [FastAPI](https://fastapi.tiangolo.com/), and [Ollama](https://ollama.com/). The project demonstrates how to wire a two-node LangGraph workflow (retrieve → generate) behind a simple REST endpoint, using a local FAISS vector store for document retrieval and a locally-hosted LLM for answer generation.

---

## ✨ Features

- **LangGraph workflow** — clean state-machine graph with `retrieve` and `generate` nodes.
- **Local LLM via Ollama** — uses `llama3` for generation and `nomic-embed-text` for embeddings (no OpenAI key required).
- **FAISS vector store** — lightweight, file-based vector store for fast similarity search.
- **FastAPI REST API** — single `POST /ask` endpoint to query the RAG pipeline.

---

## 🏗️ Project Structure

```
LangGraphSample/
├── main.py                        # FastAPI app entry point
├── pyproject.toml                 # Project metadata
├── vectorstore/                   # Persisted FAISS index (generated)
└── app/
    ├── api/
    │   └── routes.py              # FastAPI router – POST /ask
    ├── config/                    # (Reserved for configuration)
    ├── graph/
    │   ├── state.py               # GraphState TypedDict definition
    │   ├── nodes.py               # retrieve node
    │   ├── generate.py            # generate node
    │   └── workflow.py            # LangGraph StateGraph builder
    ├── llm/
    │   └── model.py               # Ollama ChatOllama wrapper (llama3)
    ├── prompts/                   # (Reserved for prompt templates)
    ├── rag/
    │   └── retriever.py           # FAISS retriever loader
    └── FAISS_Injest/
        └── create_vectorstore.py  # Script to build & save FAISS index
```

---

## ⚙️ How It Works

```
POST /ask?question=...
        │
        ▼
  ┌─────────────┐
  │  retrieve   │  ← Embeds the question with nomic-embed-text
  │   (node)   │     and searches the FAISS vector store
  └──────┬──────┘
         │  documents
         ▼
  ┌─────────────┐
  │  generate   │  ← Builds a prompt from retrieved context
  │   (node)   │     and calls llama3 via Ollama
  └──────┬──────┘
         │  answer
         ▼
     JSON response
```

### Graph State (`app/graph/state.py`)

| Field       | Type        | Description                          |
|-------------|-------------|--------------------------------------|
| `question`  | `str`       | User's input question                |
| `documents` | `List[str]` | Documents retrieved from FAISS       |
| `answer`    | `str`       | LLM-generated answer                 |

---

## 🚀 Getting Started

### Prerequisites

- **Python ≥ 3.12**
- **[Ollama](https://ollama.com/)** installed and running locally
- Required Ollama models pulled:

```bash
ollama pull llama3
ollama pull nomic-embed-text
```

### Installation

It is recommended to use [uv](https://github.com/astral-sh/uv) (already configured via `pyproject.toml`):

```bash
# Install dependencies (add them to pyproject.toml first if not present)
uv pip install fastapi uvicorn langgraph langchain langchain-community langchain-ollama faiss-cpu
```

Or with pip:

```bash
pip install fastapi uvicorn langgraph langchain langchain-community langchain-ollama faiss-cpu
```

### 1. Create the Vector Store

Run the ingest script **once** to build and persist the FAISS index:

```bash
python app/FAISS_Injest/create_vectorstore.py
```

This creates a `vectorstore/` directory in the project root with three pre-loaded facts:

- *"LangGraph is a framework for building AI workflows"*
- *"LangChain helps build LLM applications"*
- *"Ollama allows running LLMs locally"*

You can extend `texts` in `create_vectorstore.py` with your own documents.

### 2. Start the API Server

```bash
python main.py
```

The server starts at `http://127.0.0.1:8001`.

---

## 📡 API Usage

### `POST /ask`

| Parameter  | Type   | Location    | Description         |
|------------|--------|-------------|---------------------|
| `question` | string | query param | The question to ask |

**Request:**

```bash
curl -X POST "http://127.0.0.1:8001/ask?question=What+is+LangGraph"
```

**Response:**

```json
{
  "answer": "LangGraph is a framework for building AI workflows..."
}
```

You can also explore the interactive API docs at:
- **Swagger UI**: [http://127.0.0.1:8001/docs](http://127.0.0.1:8001/docs)
- **ReDoc**: [http://127.0.0.1:8001/redoc](http://127.0.0.1:8001/redoc)

---

## 🧩 Key Components

| Module | File | Description |
|--------|------|-------------|
| **Entry point** | `main.py` | Creates the FastAPI app and registers the router |
| **Router** | `app/api/routes.py` | Defines `POST /ask`, invokes the compiled graph |
| **Workflow** | `app/graph/workflow.py` | Builds and compiles the LangGraph `StateGraph` |
| **Retrieve node** | `app/graph/nodes.py` | Queries FAISS via the retriever |
| **Generate node** | `app/graph/generate.py` | Calls the LLM with a context-augmented prompt |
| **LLM** | `app/llm/model.py` | Returns a `ChatOllama` instance (`llama3`, temp=0) |
| **Retriever** | `app/rag/retriever.py` | Loads the FAISS index and returns a retriever |
| **Ingest** | `app/FAISS_Injest/create_vectorstore.py` | One-time script to embed texts and save FAISS |

---

## 🔧 Configuration

| What to change | Where |
|----------------|-------|
| LLM model name | `app/llm/model.py` → `model="llama3"` |
| Embedding model | `app/rag/retriever.py` and `app/FAISS_Injest/create_vectorstore.py` → `model="nomic-embed-text"` |
| Knowledge base documents | `app/FAISS_Injest/create_vectorstore.py` → `texts` list |
| Server host / port | `main.py` → `uvicorn.run(app, host=..., port=...)` |

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `fastapi` | Web framework |
| `uvicorn` | ASGI server |
| `langgraph` | Graph-based AI workflow orchestration |
| `langchain` | LLM chain building blocks |
| `langchain-community` | Community integrations (FAISS) |
| `langchain-ollama` | Ollama model integration |
| `faiss-cpu` | Vector similarity search |

---

## 📝 License

This project is a sample/demo. No license is specified — use freely for learning purposes.
