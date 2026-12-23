
from src.retriever import retrieve_document
from src.rag_pipeline import generate_answer
from src.evaluation import evaluate_rag

query = "What did I build during my Indpro internship?"

# Expected evaluation data
expected_keywords = [
    "React.js",
    "Svelte",
    "dynamic sliders",
    "Calendly"
]

expected_facts = [
    "Developed and enhanced the Indpro company landing page using React.js.",
    "Built an interactive IT budget calculator using Svelte",
    "Implemented dynamic sliders, input validation and responsive UI components.",
    "Integrated Calendly scheduling functionality for client meeting bookings."
]

# Retrieve documents
retrieved_documents = retrieve_document(query)

# Generate answer
answer = generate_answer(query)

# Evaluate complete RAG system
results = evaluate_rag(
    retrieved_documents,
    expected_keywords,
    expected_facts,
    query,
    answer
)

# Display results
print("\n========== RAG EVALUATION REPORT ==========")

for metric, score in results.items():
    print(f"{metric}: {score:.2f} ({score * 100:.1f}%)")

print("\n========== GENERATED ANSWER ==========")
print(answer)
