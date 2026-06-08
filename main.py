import math


def calculate(operation, a, b=None):
    """Perform basic arithmetic or square root.

    Args:
        operation: One of '+', '-', '*', '/', 'sqrt'
        a: First operand (or the number for sqrt)
        b: Second operand (required for +, -, *, /)

    Returns:
        The result of the calculation.
    """
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    elif operation == 'sqrt':
        if a < 0:
            raise ValueError("Cannot take square root of a negative number")
        return math.sqrt(a)
    else:
        raise ValueError(f"Unknown operation: '{operation}'")


def main():
    """Run a simple interactive calculator."""
    print("=== Calculator ===")
    print("Operations: +, -, *, /, sqrt")
    print("Examples:")
    print("  + 5 3    -> adds 5 + 3")
    print("  sqrt 16  -> square root of 16")
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("> ").strip()

        if user_input.lower() == 'quit':
            print("Goodbye!")
            break

        if not user_input:
            continue

        parts = user_input.split()
        op = parts[0]

        # Validate we have enough arguments
        if op == 'sqrt':
            if len(parts) < 2:
                print("Error: sqrt requires a number. Example: sqrt 16")
                continue
        else:
            if len(parts) < 3:
                print(f"Error: '{op}' requires two numbers. Example: {op} 5 3")
                continue

        # Parse numbers
        try:
            a = float(parts[1])
            if op == 'sqrt':
                b = None
            else:
                b = float(parts[2])
        except ValueError:
            print("Error: Please enter valid numbers")
            continue

        # Perform calculation
        try:
            result = calculate(op, a, b)
            print(f"= {result}")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == '__main__':
    main()