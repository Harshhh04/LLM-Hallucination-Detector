import ollama
from rag_retriever import load_documents, embed_documents, retrieve_context

# Load documents and embeddings once
_docs = load_documents()
_embeddings = embed_documents(_docs)

def generate_answer(question):
    # Try to retrieve context
    context = retrieve_context(question, _docs, _embeddings)

    if context:
        prompt = f"""
Use ONLY the following context to answer the question.

Context:
{context}

Question:
{question}
"""
        grounded = True
    else:
        prompt = f"""
Answer the following question using your general knowledge.
If you are unsure, say that you are not certain.

Question:
{question}
"""
        grounded = False

    response = ollama.chat(
        model="llama3.1",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"], grounded


if __name__ == "__main__":
    ans, grounded = generate_answer("Who invented Cursor?")
    print(ans)
    print("Grounded:", grounded)
