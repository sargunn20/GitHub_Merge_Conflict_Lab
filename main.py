def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


def calculator():
    print("=" * 40)
    print("   Simple Python Calculator")
    print("=" * 40)
    print("Operations: add, subtract, multiply, divide")
    print("Type 'quit' to exit.")
    print()

    while True:
        operation = input("Enter operation: ").strip().lower()

        if operation == "quit":
            print("Goodbye!")
            break

        if operation not in ("add", "subtract", "multiply", "divide"):
            print("Invalid operation. Please choose: add, subtract, multiply, divide")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        if operation == "add":
            result = add(a, b)
        elif operation == "subtract":
            result = subtract(a, b)
        elif operation == "multiply":
            result = multiply(a, b)
        elif operation == "divide":
            result = divide(a, b)

        print(f"Result: {result}")
        print()


if __name__ == "__main__":
    calculator()
