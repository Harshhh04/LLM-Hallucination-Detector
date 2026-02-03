# Product Requirements Document (PRD)

## Project Name
LLM Hallucination Detection System (RAG-based)

## Problem Statement
Large Language Models (LLMs) often generate confident but incorrect responses (hallucinations), making it difficult to trust their outputs in real-world applications.

## Goal
Build a system that detects hallucinations in LLM-generated answers by grounding responses in external documents and evaluating factual consistency.

## Key Objectives
- Detect hallucinated or unsupported answers
- Ground responses using external reference content
- Assign a hallucination risk score with a clear verdict
- Keep the system fully local and cost-free

## Scope
- Single-question evaluation via CLI
- Local document-based retrieval (RAG)
- LLM-based hallucination evaluation
- Structured JSON output

## Out of Scope
- Web UI
- Real-time streaming
- Online search or web crawling
- Paid APIs or external services

## Success Metrics
- Correct identification of hallucinated answers
- Consistent JSON evaluation output
- Safe handling of unknown or out-of-domain queries
