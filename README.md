# RAG Notes

A local Retrieval-Augmented Generation (RAG) application built with LangChain, Ollama, ChromaDB, and Streamlit.

## Features

- Upload and process documents
- Local vector database using ChromaDB
- Local LLM integration with Ollama
- Semantic search and retrieval
- Streamlit user interface
- Modular RAG pipeline

## Tech Stack

- Python
- LangChain
- Ollama
- ChromaDB
- Streamlit

## Project Structure

```bash
rag-notes/
│
├── data/
├── src/
│   ├── chain.py
│   ├── config.py
│   ├── ingest.py
│   └── retriever.py
│
├── vectorstore/
├── .env
├── app.py
├── requirements.txt
└── setup_rag.sh
```

## Installation

Clone repository:

```bash
git clone https://github.com/your-username/rag-notes.git
cd rag-notes
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / MacOS

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Ollama

Start Ollama locally:

```bash
ollama run llama3
```

## Run Application

```bash
streamlit run app.py
```

## Environment Variables

Create `.env` file:

```env
MODEL_NAME=llama3
```

## Notes

- `.venv/`
- `.env`
- `vectorstore/`

are excluded from GitHub using `.gitignore`.

## Author

Built for learning and experimenting with Local RAG pipelines.