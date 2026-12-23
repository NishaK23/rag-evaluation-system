def create_prompt(context, question):

    prompt = f"""
    You are a helpful AI assistant.

    Answer the user's question using only the
    information provided in the context.

    If the answer is not available in the context,
    clearly say that you don't have enough information.

    Do not make up information.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    return prompt