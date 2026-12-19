# Tool 1: Calculator function that performs basic arithmetic operations based on the provided operator.
def calculator(a,b,operator):
    if operator == "add":
        return a + b
    elif operator == "minus":
        return a - b
    elif operator == "multiply":
        return a * b
    elif operator == "divide":
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operator"