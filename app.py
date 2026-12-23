
import streamlit as st
import uuid

from src.ingestion import ingest_document
from src.rag_pipeline import generate_answer

st.set_page_config(
    page_title="RAG Evaluation System",
    page_icon="📚",
    layout="centered"
)

st.title("RAG Evaluation System")
st.write("Upload a document, ask questions and generate context-aware answers.")

st.divider()

# Document upload
st.subheader("1. Upload Document")

file = st.file_uploader(
    "Choose your document",
    type=["pdf", "docx", "txt", "md"]
)

if st.button("Upload Document"):
    if file is None:
        st.warning("Please select a document first.")
    else:
        try:
            document_id = str(uuid.uuid4())

            with st.spinner("Processing document..."):
                chunk_count = ingest_document(file, document_id)

            st.success("Document uploaded successfully!")
            st.write(f"Chunks stored: {chunk_count}")

        except Exception as error:
            st.error(f"Upload failed: {error}")

st.divider()

# Ask questions
st.subheader("2. Ask a Question")

question = st.text_input("Enter your question")

if st.button("Generate Answer"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Generating answer..."):
                answer = generate_answer(question)

            st.subheader("Generated Answer")
            st.write(answer)

        except Exception as error:
            st.error(f"Answer generation failed: {error}")
