
from src.text_processor import clean_text, chunk_text

sample_text = """
Artificial Intelligence is a field of computer science.

Machine Learning is a subset of Artificial Intelligence.

Deep Learning uses neural networks to learn complex patterns.
"""

cleaned_text = clean_text(sample_text)

chunks = chunk_text(
    cleaned_text,
    chunk_size=50,
    overlap=10
)

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk)
