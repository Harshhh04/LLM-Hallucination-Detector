# LLM Hallucination Detection System (RAG-based)

A fully local, cost-free system to detect hallucinations in LLM-generated responses using document-based context retrieval (RAG) and a secondary evaluator LLM.

---

## 🔍 What This Project Does

This project answers user questions using an LLM and then **detects whether the generated answer is hallucinated** by:

- Retrieving relevant external documents (RAG)
- Generating grounded or ungrounded answers
- Evaluating factual consistency using a second LLM
- Producing a structured hallucination score and verdict

The system is designed to **answer all questions** while clearly flagging unreliable or ungrounded responses.

---

## 🧠 Key Features

- Retrieval-Augmented Generation (RAG)
- Transformer-based semantic similarity (sentence-transformers)
- Grounded vs ungrounded answer detection
- LLM-based hallucination evaluation
- Structured JSON outputs
- Command-line interface (CLI)
- Fully local and free (Ollama, no paid APIs)

---

## 🏗️ Architecture (High Level)

User Question
↓
Context Retrieval (RAG)
↓
Answer Generation (LLM)
↓
Hallucination Evaluation (LLM)
↓
Score + Verdict (JSON)


---

## 🛠️ Tech Stack

- Python
- Ollama (llama3.1)
- sentence-transformers
- NumPy

---

## 📁 Project Structure

.
├── app.py
├── run_pipeline.py
├── generate_answer.py
├── hallucination_detector.py
├── rag_retriever.py
├── test_ollama.py
│
├── data/
│ └── knowledge.txt
│
├── prompts/
│ └── evaluator.txt
│
├── docs/
│ ├── PRD.md
│ ├── architecture.md
│ ├── evaluation.md
│ ├── design_decisions.md
│ └── limitations.md
│
├── requirements.txt
└── .gitignore


---

## ⚙️ Setup

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
2️⃣ Start Ollama model
ollama run llama3.1
▶️ How to Run
Ask any question from the terminal:

python app.py "Did Elon Musk invent Python?"
📊 Example Output
{
  "hallucination_score": 0.9,
  "verdict": "Hallucinated",
  "explanation": "The answer contradicts the retrieved context."
}
⚠️ Known Limitations
Knowledge is limited to the local document corpus

No real-time web search

Out-of-domain questions may produce ungrounded answers (flagged accordingly)

Details are documented in docs/limitations.md.

🚀 Future Improvements
Web-based retrieval

Vector database integration

Hybrid hallucination scoring

Batch evaluation on datasets

👤 Author
Harsh Walunjkar

📄 License
This project is for educational and portfolio purposes.


---

# ✅ After adding README

Run these commands:

```powershell
git add README.md
git commit -m "Add project README"
git push
