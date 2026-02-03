from sentence_transformers import SentenceTransformer
import numpy as np

# Load embedding model once
_model = SentenceTransformer("all-MiniLM-L6-v2")

def load_documents():
    with open("data/knowledge.txt", "r", encoding="utf-8") as f:
        docs = [d.strip() for d in f.read().split("\n\n") if d.strip()]
    return docs

def embed_documents(docs):
    return _model.encode(docs)

def retrieve_context(question, docs, embeddings, top_k=2):
    q_emb = _model.encode([question])[0]
    scores = np.dot(embeddings, q_emb)
    top_indices = scores.argsort()[-top_k:][::-1]
    return [docs[i] for i in top_indices]


if __name__ == "__main__":
    docs = load_documents()
    emb = embed_documents(docs)
    ctx = retrieve_context("Who invented Python?", docs, emb)
    print(ctx)
