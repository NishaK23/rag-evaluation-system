from sentence_transformers import SentenceTransformer

model=SentenceTransformer("all-MiniLM-L6-v2")
#Loads the pre-trained embedding model.

#converting one statement into numerics
def generate_embedding(text):
    embedding=model.encode(text)
    #.encode() converts the input text into a numerical vector.
    return embedding

#converting batches of chunks
def generate_embeddings(chunks):
    embeddings=model.encode(chunks)
    return embeddings