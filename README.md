# Multi-Agent RAG Pipeline

A simple RAG pipeline that routes queries between structured (SQL) and unstructured (documents) sources — or both — before generating a final cited answer.

**Stack:** LangGraph · Groq · ChromaDB · SQLite · sentence-transformers

---

## Setup

**1. Clone and enter the project**
```bash
cd multiagent_rag
```

**2. Copy the env file and add your Groq API key**
```bash
cp .env.example .env
```
Open `.env` and replace `your-key-here` with your actual key from https://console.groq.com

**3. Create and activate a virtual environment**
```bash
python -m venv venv

# mac/linux
source venv/bin/activate

# windows
venv\Scripts\activate
```

**4. Install dependencies**
```bash
pip install -r requirements.txt
```

**5. Run**
```bash
python main.py
```

Everything else is automatic — database setup, document ingestion, and model download (~80MB, first run only) all happen on startup.

---

## What it can do

| Query type | Example |
|------------|---------|
| Structured | "How many products are in stock?" |
| Unstructured | "What is the return policy for digital products?" |
| Hybrid | "What does the warranty policy say and how many orders are completed?" |

Type `exit` to quit.

---

## Project structure

```
multiagent_rag/
├── main.py              # entry point
├── config.py            # env vars and constants
├── embeddings.py        # local sentence-transformers setup
├── ingest.py            # loads and chunks docs into ChromaDB
├── graph/
│   ├── state.py         # shared pipeline state
│   ├── pipeline.py      # LangGraph graph definition
│   └── nodes/
│       ├── router.py          # classifies query type
│       ├── sql_agent.py       # text-to-SQL
│       ├── vector_retriever.py # ChromaDB search
│       ├── combiner.py        # merges context
│       └── synthesizer.py     # generates final answer
├── db/
│   └── setup.py         # SQLite schema + seed data
└── data/
    └── sample_docs/     # documents to ingest
```