from os import name
import ollama;
from tools.calculator import calculator
from datetime import datetime

# 1. Import the necessary libraries and modules
# 2.Tell the model about the tools it can use and how to use them
tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform basic arithmetic operations: addition, subtraction, multiplication, and division.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": { "type": "number", "description": "The first number" },
                    "b": { "type": "number", "description": "The second number" },
                    "operator": { "type": "string", "enum": ["add", "minus", "multiply", "divide"], "description": "The operation to perform" }
                },
                "required": ["a", "b", "operator"]
            }
        }
    }
]

system_message = {
    "role": "system",
    "content": """
    You are a helpful AI assistant.

    Important rules:
    1. Answer clearly and concisely.
    2. Use the conversation history and user-provided context.
    3. Never invent statistics or current information.
    4. Use the calculator tool for arithmetic calculations
       involving addition, subtraction, multiplication and division.
    5. Never guess calculation results.
    6. Division by zero is undefined. Explain this clearly.
    7. If a question is unclear, ask for clarification.
    """
}

messages = [system_message]

print("Welcome to Local Assistant!")
print("Type 'exit' to stop the chat")


while True:    
    question = input("You: ")

    if question.lower() == "exit":
        print("Exiting the chat. Goodbye!")
        break

    current_date = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")

    messages[0]["content"] += f"""
                          \nToday's date and local time is: {current_date}. 
                          Use this date whenever the user asks about today's date. {system_message["content"]}
                          """
    messages.append(
        {"role": "user", 
         "content": question}  )

    response = ollama.chat(
        model="qwen2.5:1.5b", 
        messages   =   messages,
        tools   =   tools
    )

    print("Assistant:", response["message"]["content"])

    # if response.message.tool_calls:
    #     messages.append(response.message)
    #     tool_call = response.message.tool_calls[0]
    #     tool_name = tool_call.name
    #     tool_args = tool_call.arguments

    #     if tool_name == "calculator":
    #         a = tool_args.get("a")
    #         b = tool_args.get("b")
    #         operator = tool_args.get("operator")
    #         result = calculator(a, b, operator)
    #         print(f"Calculator Result: {result}")