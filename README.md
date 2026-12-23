
# RAG Evaluation System

A Retrieval-Augmented Generation (RAG) application that processes documents, retrieves relevant information using semantic search, generates context-aware answers using an LLM, and evaluates the quality of generated responses.

## Features

- Multi-format document ingestion (PDF, DOCX, TXT, MD)
- Text extraction and preprocessing
- Sentence-aware text chunking with overlap
- Semantic embeddings using Sentence Transformers
- Vector storage and similarity search using ChromaDB
- Context-based answer generation using Groq LLM
- RAG evaluation using multiple metrics
- REST API integration using FastAPI

## Architecture

1. Document Upload
2. File Validation
3. Text Extraction
4. Text Cleaning and Chunking
5. Embedding Generation
6. Vector Storage in ChromaDB
7. Semantic Retrieval
8. Prompt Construction
9. LLM Response Generation
10. RAG Evaluation

## Evaluation Metrics

- Context Precision
- Context Recall
- Faithfulness
- Answer Relevancy

## Technologies Used

- Python
- FastAPI
- ChromaDB
- Sentence Transformers
- Groq API
- Hugging Face
- Uvicorn

## Project Setup

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/rag_evaluation_system.git
cd rag_evaluation_system
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

## Run the Application

Start the FastAPI server:

```bash
uvicorn src.api:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API health check |
| POST | /ask | Generate an answer |
| POST | /evaluate | Generate and evaluate an answer |

## Evaluation

The system evaluates retrieved context and generated responses using four metrics. Scores are intended as experimental quality indicators and may vary depending on the document, question, and evaluation method.
