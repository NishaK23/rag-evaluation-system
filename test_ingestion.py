
from src.ingestion import ingest_document
from src.vector_store import collection

# Open your document
with open("documents/NISHA_K.pdf", "rb") as file:

    # Process and store the document
    total_chunks = ingest_document(
        file,
        document_id="sample_document"
    )

print("Document ingested successfully!")
print("Total chunks created:", total_chunks)
print("Total documents stored:", collection.count())
print("\nChecking stored chunks:")
results = collection.get(
    where={"document_id": "sample_document"},
    include=["documents", "metadatas"]
)
for i, chunk in enumerate(results["documents"]):
    print(f"\nChunk {i + 1}:")
    print("Beginning:", chunk[:200])
    print("Ending:", chunk[-250:])