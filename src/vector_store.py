import chromadb

#create a persistent chromadb client
client=chromadb.PersistentClient(path="./chroma_db")
#PersistentClient() because we don't want our stored document embeddings to disappear when the application closes.
#Saves database data to your computer

collection = client.get_or_create_collection(name="rag_documents")
# Create a collection to store document chunks and embeddings

#Add a function to store chunks 
def add_documents(chunks, embeddings, document_id):
    
    collection.delete(
        where={"document_id": document_id}
    )

    ids = [
        f"{document_id}_chunk_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {
            "document_id": document_id,
            "chunk_index": i
        }
        for i in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

#upsert():Inserts new records or updates existing records
#Our embedding generator returns a NumPy array. ChromaDB accepts embeddings as lists of numbers, 
# so .tolist() converts the array into a regular Python list.

#search collection only the relevant chunks for query asked by user
def search_documents(query_embedding, n_results=2):

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=n_results,
        include=["documents", "metadatas", "distances"]
    )

    return results

print("Database path: ./chroma_db")
print("Total stored documents:", collection.count())