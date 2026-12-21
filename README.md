# Projet-LLM — Sport document assistant (RAG)

A retrieval-augmented question answering assistant over a corpus of sport
documents. Ask a question in natural language, get an answer grounded in the
source PDFs, with the documents it used available for download.

## How it works

```
question → embedding (Mistral) → vector search (Qdrant) → confidence check
         → context assembly → answer generation (Mistral) → answer + sources
```

The pipeline refuses to answer rather than guess. If the best retrieved chunk
scores below 0.5, it returns "Je ne trouve pas cette information dans les
documents disponibles" instead of generating from thin context. This was added
specifically to cut hallucinations: an assistant that admits ignorance is more
useful than one that invents.

Sources are deduplicated and returned with every answer, and each source PDF is
downloadable straight from the interface — so any claim can be traced back to
the document it came from.

## Stack

Python · Streamlit · Qdrant (vector database) · Mistral (embeddings and
generation)

## Repository

```
app/
  app.py                   Streamlit interface
  utils/
    rag_pipeline.py        orchestration: embed → search → threshold → generate
    qdrant_connector.py    vector store access
    mistral_rag.py         embedding and generation calls
scripts/                   corpus ingestion and indexing
data/documents_sport/      source PDFs
requirements.txt
```

## Running it

```bash
git clone https://github.com/adrienb03/Projet-LLM
cd Projet-LLM
pip install -r requirements.txt
streamlit run app/app.py
```

Qdrant and Mistral access is configured in `app/utils/` — see
`qdrant_connector.py` and `mistral_rag.py`.

Documents are indexed beforehand with the scripts in `scripts/`.

## Context

Personal study project on LLMs and retrieval-augmented generation,
IMT Atlantique, 2026.
