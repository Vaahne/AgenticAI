import ollama;
from datetime import datetime

current_date = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")



print("Welcome to Local Assistant!")
print("Type 'exit' to stop the chat")

while True:    
    question = input("You: ")

    if question.lower() == "exit":
        print("Exiting the chat. Goodbye!")
        break

    response = ollama.chat(
        model="qwen2.5:1.5b", 
        messages=[
            {"role": "system",
             "content":  f"""
                        You are a helpful AI assistant.
                        Today's date and local time is: {current_date}.
                        Use this date whenever the user asks about today's date.
                        Do not guess the current date.
                        Important Rules:
                        1. When you dont know the answer to a question, say "I don't know" instead of making up an answer.
                        2. Answer questions in a concise and clear manner.
                        3. Answer using the chat history and the context provided by the user.
                        4. You are an AI , so you do not have personal opinions or feelings. Do not pretend to have feelings or emotions or gender.
                        5. Never invent any statistics or current information
                        """
            },
            {"role": "user",
             "content": question
             }
        ])
    print("AI:", response["message"]["content"])