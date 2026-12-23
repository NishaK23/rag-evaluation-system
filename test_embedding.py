from src.embedding_generator import generate_embeddings

chunks = [
    "Machine learning helps computers learn from data.",
    "Deep learning uses neural networks.",
    "Natural language processing works with human language."
]

embeddings = generate_embeddings(chunks)

print("Embeddings generated successfully!")
print("Embeddings shape:", embeddings.shape)
print("Number of chunks:", len(chunks))
print("Number of embeddings:", len(embeddings))