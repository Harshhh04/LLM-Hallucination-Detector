# Design Decisions

## Why Retrieval-Augmented Generation (RAG)?
RAG grounds model responses in external documents, reducing reliance on model memory and lowering hallucination risk.

## Why Two LLMs?
- One LLM generates answers
- A second LLM evaluates factual consistency
This separation reduces self-confirmation bias.

## Why Local Models (Ollama)?
- No cost
- No API limits
- Fully reproducible
- Suitable for offline evaluation

## Why CLI Interface?
- Simple to use
- Scriptable
- Common in internal engineering tools

## Why JSON Output?
- Machine-readable
- Easy integration into pipelines
- Consistent evaluation format
