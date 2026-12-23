
import os
import tempfile
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.rag_pipeline import generate_answer
from src.retriever import retrieve_document
from src.evaluation import evaluate_rag

from pathlib import Path
from fastapi import UploadFile, File
from src.ingestion import ingest_document

app = FastAPI(
    title="RAG Evaluation System",
    description="An API for document-based question answering and RAG evaluation",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=1)


class EvaluationRequest(BaseModel):
    question: str = Field(..., min_length=1)
    expected_keywords: list[str]
    expected_facts: list[str]


@app.get("/")
def home():
    return {"message": "RAG Evaluation System API is running"}


@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        answer = generate_answer(request.question)

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.post("/evaluate")
def evaluate_question(request: EvaluationRequest):
    try:
        documents = retrieve_document(request.question)
        answer = generate_answer(request.question)

        results = evaluate_rag(
            documents,
            request.expected_keywords,
            request.expected_facts,
            request.question,
            answer
        )

        return {
            "question": request.question,
            "answer": answer,
            "evaluation": results
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    allowed_extensions = {".pdf", ".docx", ".txt", ".md"}

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format"
        )

    temp_path = None

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:
            temp_file.write(content)
            temp_path = temp_file.name

        with open(temp_path, "rb") as uploaded_file:

            chunks = ingest_document(
                uploaded_file,
                document_id=Path(file.filename).stem
            )

        return {
            "message": "Document uploaded successfully",
            "filename": file.filename,
            "chunks_created": chunks
        }

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
