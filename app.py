
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="RAG Evaluation System",
    page_icon="📚",
    layout="centered"
)

st.title("RAG Evaluation System")
st.write("Upload a document, ask questions and evaluate AI-generated answers.")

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
            response = requests.post(
                f"{API_URL}/upload",
                files={
                    "file": (
                        file.name,
                        file.getvalue(),
                        file.type
                    )
                }
            )

            if response.ok:
                st.success("Document uploaded successfully!")
                st.json(response.json())
            else:
                st.error(response.text)

        except requests.RequestException as error:
            st.error(f"API connection failed: {error}")

st.divider()

# Ask questions
st.subheader("2. Ask a Question")

question = st.text_input(
    "Enter your question"
)

if st.button("Generate Answer"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            response = requests.post(
                f"{API_URL}/ask",
                json={"question": question}
            )

            if response.ok:
                st.subheader("Generated Answer")
                st.write(response.json()["answer"])
            else:
                st.error(response.text)

        except requests.RequestException as error:
            st.error(f"API connection failed: {error}")

st.divider()


