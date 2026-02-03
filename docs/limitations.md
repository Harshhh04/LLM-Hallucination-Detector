# Limitations & Future Work

## Current Limitations
- Knowledge limited to local document corpus
- No real-time web search
- Semantic similarity may retrieve weakly related documents
- Evaluation relies on LLM judgment

## Known Failure Modes
- Out-of-domain queries may produce ungrounded answers
- Incorrect context retrieval can increase hallucination risk

## Mitigations
- Similarity thresholding
- Grounded vs ungrounded answer modes
- Conservative hallucination scoring

## Future Improvements
- Web-based retrieval
- Vector database integration
- Hybrid scoring (LLM + embeddings)
- Batch evaluation on datasets
