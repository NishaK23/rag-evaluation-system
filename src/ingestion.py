
from src.document_processor import extract_text
from src.text_processor import clean_text, chunk_text
from src.embedding_generator import generate_embeddings
from src.vector_store import add_documents
def ingest_document(uploaded_file, document_id):

    # 1. Extract text
    extracted_text = extract_text(uploaded_file)

    # 2. Check whether text was extracted
    if not extracted_text.strip():
        raise ValueError("No readable text found in the document.")

    # 3. Clean text
    cleaned_text = clean_text(extracted_text)

    # 4. Create chunks
    chunks = chunk_text(cleaned_text)

    # 5. Check whether chunks were created
    if not chunks:
        raise ValueError("No chunks were created.")

    # 6. Generate embeddings
    embeddings = generate_embeddings(chunks)

    # 7. Store in ChromaDB
    add_documents(chunks, embeddings, document_id)

    return len(chunks)
