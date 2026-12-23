# RAG Evaluation System

A document-based Retrieval-Augmented Generation (RAG) application that allows users to upload documents, retrieve relevant information through semantic search, and generate context-aware answers using a Large Language Model (LLM).

The system also evaluates retrieval and response quality using multiple RAG evaluation metrics.

## Key Features

- Multi-format document ingestion (PDF, DOCX, TXT, MD).
- Text extraction, cleaning, and preprocessing.
- Sentence-aware text chunking with overlap.
- Semantic embeddings using Sentence Transformers.
- Persistent vector storage using ChromaDB.
- Similarity-based document retrieval.
- Context-aware answer generation using Groq LLM.
- RAG evaluation using multiple quality metrics.
- REST API development using FastAPI.
- Interactive frontend using Streamlit.

## System Architecture

1. Document Upload
2. File Validation
3. Text Extraction
4. Text Cleaning and Chunking
5. Embedding Generation
6. Vector Storage in ChromaDB
7. Semantic Retrieval
8. Prompt Construction
9. LLM Response Generation
10. Retrieval and Response Evaluation

## Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Backend:** FastAPI
- **Vector Database:** ChromaDB
- **Embedding Model:** Sentence Transformers (all-MiniLM-L6-v2)
- **LLM:** Groq API
- **Document Processing:** PyPDF, python-docx
- **Environment Management:** Python venv, python-dotenv
- **API Server:** Uvicorn

## Project Structure

```text
rag_evaluation_system/
│
├── src/
│   ├── api.py
│   ├── validators.py
│   ├── document_processor.py
│   ├── text_processor.py
│   ├── embedding_generator.py
│   ├── vector_store.py
│   ├── ingestion.py
│   ├── retriever.py
│   ├── prompt_template.py
│   ├── llm.py
│   ├── rag_pipeline.py
│   └── evaluation.py
│
├── app.py
├── test_ingestion.py
├── test_vector.py
├── test_evaluation.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/NishaK23/rag-evaluation-system.git
cd rag-evaluation-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your Groq API key.

## Running the Application

The application uses a FastAPI backend and a Streamlit frontend.

### 1. Start the FastAPI Backend

```bash
uvicorn src.api:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

### 2. Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run app.py
```

The frontend will open at:

`http://localhost:8501`

### 3. API Documentation

FastAPI interactive documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API health check |
| POST | `/upload` | Upload and ingest a document |
| POST | `/ask` | Generate an answer from retrieved context |
| POST | `/evaluate` | Evaluate retrieval and generated response quality |

## RAG Evaluation Metrics

The system evaluates retrieval and answer quality using four metrics:

- **Context Precision:** Measures the relevance of retrieved document chunks.
- **Context Recall:** Checks whether expected information is present in the retrieved context.
- **Faithfulness:** Evaluates whether generated answers are supported by the retrieved context.
- **Answer Relevancy:** Measures how relevant the generated answer is to the user's question.

The evaluation implementation uses keyword-based checks and LLM-based scoring as experimental quality indicators. These scores are not intended to represent standardized benchmark results.

## Future Improvements

- Improve retrieval accuracy through advanced retrieval strategies.
- Add support for larger document collections.
- Enhance evaluation with standardized RAG evaluation frameworks.
- Deploy the application for public access.

## Author

**Nisha K.**

GitHub: https://github.com/NishaK23