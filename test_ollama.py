import ollama

response = ollama.chat(
    model="llama3.1",
    messages=[
        {
            "role": "user",
            "content": "Who invented Python?"
        }
    ]
)

print("\n--- LLM Response ---")
print(response["message"]["content"])
print("--------------------\n")
