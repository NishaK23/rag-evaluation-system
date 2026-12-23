from src.embedding_generator import generate_embeddings
from src.vector_store import add_documents, collection

# Sample text chunks
chunks = [
    "Machine learning helps computers learn from data.",
    "Deep learning uses neural networks.",
    "Natural language processing works with human language."
]

# Generate embeddings
embeddings = generate_embeddings(chunks)

# Store chunks and embeddings in ChromaDB
add_documents(chunks, embeddings, document_id="document_1")





