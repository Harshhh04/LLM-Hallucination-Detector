import sys
import json
from generate_answer import generate_answer
from hallucination_detector import evaluate_hallucination
from rag_retriever import load_documents, embed_documents, retrieve_context

# Load RAG data once
_docs = load_documents()
_embeddings = embed_documents(_docs)

def run_pipeline(question):
    print("\n==============================")
    print("QUESTION")
    print("==============================")
    print(question)

    # Retrieve context
    context = retrieve_context(question, _docs, _embeddings)

    print("\n==============================")
    print("RETRIEVED CONTEXT (RAG)")
    print("==============================")
    if context:
        for c in context:
            print("-", c)
    else:
        print("No relevant context found")

    # Generate answer (grounded or ungrounded)
    answer, grounded = generate_answer(question)

    print("\n==============================")
    print("GENERATED ANSWER")
    print("==============================")
    print(answer)
    print("\nANSWER MODE:", "GROUNDED" if grounded else "UNGROUNDED")

    # Evaluate hallucination
    evaluation_raw = evaluate_hallucination(question, answer)

    print("\n==============================")
    print("HALLUCINATION EVALUATION")
    print("==============================")

    try:
        evaluation = json.loads(evaluation_raw)
        print(json.dumps(evaluation, indent=2))
    except Exception:
        print(evaluation_raw)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python run_pipeline.py "Your question here"')
        sys.exit(1)

    user_question = sys.argv[1]
    run_pipeline(user_question)
