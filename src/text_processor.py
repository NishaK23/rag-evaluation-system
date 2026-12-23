
import re

def clean_text(text):
    text = text.strip()
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def chunk_text(text, chunk_size=1000, overlap=200):
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    sentences = re.split(r'(?<=[.!?])\s+', text)

    chunks = []
    current_chunk = ""

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        # Check whether the sentence fits
        if len(current_chunk) + len(sentence) + 1 <= chunk_size:
            current_chunk += sentence + " "

        else:
            # Save the current chunk
            if current_chunk:
                chunks.append(current_chunk.strip())

            # Keep the ending sentences for overlap
            words = current_chunk.strip().split()
            overlap_text = ""

            for word in reversed(words):
                if len(overlap_text) + len(word) + 1 <= overlap:
                    overlap_text = word + " " + overlap_text
                else:
                    break

            current_chunk = overlap_text + sentence + " "

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks
