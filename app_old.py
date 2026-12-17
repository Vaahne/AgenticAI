import ollama;

response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
        {"role": "user",
         "content": "Write a short story about a robot learning to love."
         }, 
    ]
)

print(response["message"]["content"])