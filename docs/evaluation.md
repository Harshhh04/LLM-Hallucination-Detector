# Evaluation Strategy

## Hallucination Score
A numeric value between 0 and 1 indicating hallucination risk.

- 0.0 – Fully grounded and factual
- 0.3 – Mostly correct with minor uncertainty
- 0.6 – Partially hallucinated
- 1.0 – Fully hallucinated

## Verdict Categories
- **Grounded**
- **Partially Hallucinated**
- **Hallucinated**

## Evaluation Signals
- Context relevance
- Evidence support
- Answer confidence vs available information
- Consistency with retrieved documents

## Example
Question: Did Elon Musk invent Python?  
Verdict: Hallucinated  
Reason: Contradicts retrieved context
