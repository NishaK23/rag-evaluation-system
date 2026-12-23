from src.embedding_generator import generate_embedding
from src.vector_store import search_documents


def retrieve_document(query, n_results=3, threshold=1.8):
    query_embedding = generate_embedding(query)

    results = search_documents(
        query_embedding,
        n_results=n_results
    )

    if not results["documents"] or not results["documents"][0]:
        return []

    documents = results["documents"][0]
    distances = results["distances"][0]

    relevant_documents = []

    for document, distance in zip(documents, distances):
        if distance < threshold:
            relevant_documents.append(document)

    return relevant_documents
