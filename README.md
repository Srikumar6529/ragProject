# Source-Grounded Document Q&A with RAG

Source-Grounded Document Q&A is a Retrieval-Augmented Generation (RAG) application that answers questions over a custom document collection using source-aware retrieval and grounded generation. The system indexes local documents, retrieves the most relevant context for a user query with FAISS, and uses Claude to generate answers constrained to the retrieved evidence.

This project was built to demonstrate practical applied AI engineering skills rather than a notebook-only prototype. It includes an API layer, retrieval pipeline, frontend interface, source transparency, and lightweight evaluation signals for reliability and debugging.

## Why this project

Large language models are often strong at language generation but weak when asked to answer questions tied to specific private or domain documents. A RAG pipeline addresses that limitation by retrieving external knowledge at inference time and injecting it into the model prompt.

This project focuses on the core engineering pieces recruiters usually want to see in an applied AI portfolio project:

- end-to-end RAG workflow
- API-backed architecture
- vector search over embedded documents
- source-grounded responses
- evaluation metadata for observability
- clean, testable project structure

## Features

- Document ingestion from local text files
- Chunking pipeline for retrieval preparation
- Dense embedding generation using Sentence Transformers
- FAISS-based similarity search
- Claude-powered answer generation
- Streamlit user interface for querying and inspection
- Source-aware responses
- Evaluation summary including latency, source coverage, and support status

## System Architecture

The application is split into two layers:

### Backend
The FastAPI backend handles indexing and question answering.

Core responsibilities:
- load and chunk documents
- embed chunks
- build and query the FAISS index
- retrieve relevant chunks for a question
- call Claude with the retrieved context
- return answer, retrieved evidence, and evaluation data

### Frontend
The Streamlit frontend provides a lightweight interface for:
- indexing documents
- entering natural language questions
- viewing answers
- inspecting retrieved chunks
- reviewing evaluation output

## Project Structure

```bash
rag_project/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── rag/
│   │   ├── loader.py
│   │   ├── chunker.py
│   │   ├── embedder.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   ├── generator.py
│   │   └── pipeline.py
│   ├── eval/
│   │   └── metrics.py
│   └── utils/
│       └── helpers.py
│
├── data/
│   └── docs/
│
├── faiss_index/
│
├── streamlit_app.py
├── requirements.txt
├── .env
└── README.md
