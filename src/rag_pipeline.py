from src.retriever import retrieve_document
from src.prompt_template import create_prompt
from src.llm import generate_response

def generate_answer(query):
    documents = retrieve_document(query)

    print("\nRetrieved Documents:")

    for i, document in enumerate(documents):
        print(f"\nRetrieved Chunk {i + 1}:")
        print(document)

    context = "\n\n".join(documents)

    print("\nGenerated Context:")
    print(context)

    prompt = create_prompt(context, query)
    answer = generate_response(prompt)

    return answer

if __name__ == "__main__":

    query = input("Enter your question: ")

    answer = generate_answer(query)

    print("\nGenerated Answer:")
    print(answer)