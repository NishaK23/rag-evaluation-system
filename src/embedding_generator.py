import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)


def generate_embedding(text):
    embedding = embedding_model.embed_query(text)
    return np.array(embedding, dtype=np.float32)


def generate_embeddings(chunks):
    embeddings = embedding_model.embed_documents(chunks)
    return np.array(embeddings, dtype=np.float32)