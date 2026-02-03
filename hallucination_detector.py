import ollama
import json

def evaluate_hallucination(question, answer):
    with open("prompts/evaluator.txt", "r") as f:
        prompt = f.read()

    prompt = prompt.replace("{{question}}", question)
    prompt = prompt.replace("{{answer}}", answer)

    response = ollama.chat(
        model="llama3.1",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]


if __name__ == "__main__":
    question = "Who invented Python?"
    answer = "Python was invented by Elon Musk."

    result = evaluate_hallucination(question, answer)
    print(result)
