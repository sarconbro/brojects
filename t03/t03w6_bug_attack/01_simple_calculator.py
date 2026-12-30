"""Bug Attack: Challenge 1 - Simple Calculator (term 3, week 6, debugging)."""

# Goal: a small calculator for +, -, * and /.
# Bug: the check for zero was the wrong way round (num2 == 0), so valid
# divisions ended in the error message.
# Fix: changed the condition to num2 != 0.

def simple_calculator(num1, num2, operation):
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error: Cannot divide by zero!")
            return
    else:
        print("Invalid operation!")
        return
    print(f"Result: {result}")


simple_calculator(15, 3, "/")  # should be 5.0
