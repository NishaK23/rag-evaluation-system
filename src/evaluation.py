
from src.llm import generate_response


def calculate_context_precision(retrieved_documents, expected_keywords):

    if not retrieved_documents:
        return 0

    relevance_labels = []

    for document in retrieved_documents:
        document = document.lower()

        relevant = any(
            keyword.lower() in document
            for keyword in expected_keywords
        )

        relevance_labels.append(1 if relevant else 0)

    return sum(relevance_labels) / len(relevance_labels)


def calculate_context_recall(retrieved_documents, expected_facts):

    if not expected_facts:
        return 0

    retrieved_context = " ".join(retrieved_documents).lower()
    retrieved_count = 0

    for fact in expected_facts:
        if fact.lower() in retrieved_context:
            print("MATCHED:", fact)
            retrieved_count += 1
        else:
            print("NOT MATCHED:", fact)

    return retrieved_count / len(expected_facts)


def calculate_faithfulness(context, answer):

    prompt = f"""
    Evaluate whether the answer is supported by the context.

    Context:
    {context}

    Answer:
    {answer}

    Return only a numerical score between 0 and 1.
    1 means all claims are supported.
    0 means none are supported.
    Do not provide explanations.
    """

    score = generate_response(prompt)

    try:
        score = float(score.strip())
        return score if 0 <= score <= 1 else 0
    except (ValueError, AttributeError):
        return 0


def calculate_answer_relevancy(question, answer):

    prompt = f"""
    Evaluate how relevant the answer is to the question.

    Question:
    {question}

    Answer:
    {answer}

    Return only a numerical score between 0 and 1.
    1 means highly relevant.
    0 means completely irrelevant.
    Do not provide explanations.
    """

    score = generate_response(prompt)

    try:
        score = float(score.strip())
        return score if 0 <= score <= 1 else 0
    except (ValueError, AttributeError):
        return 0

def evaluate_rag(
    retrieved_documents,
    expected_keywords,
    expected_facts,
    question,
    answer
):

    context = "\n\n".join(retrieved_documents)

    precision = calculate_context_precision(
        retrieved_documents,
        expected_keywords
    )

    recall = calculate_context_recall(
        retrieved_documents,
        expected_facts
    )

    faithfulness = calculate_faithfulness(
        context,
        answer
    )

    relevancy = calculate_answer_relevancy(
        question,
        answer
    )

    results = {
        "Context Precision": precision,
        "Context Recall": recall,
        "Faithfulness": faithfulness,
        "Answer Relevancy": relevancy
    }

    return results
