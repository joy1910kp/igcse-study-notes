"""A simple (non-scientific) command-line calculator.

Supports addition, subtraction, multiplication and division.
Run with:  python calculator.py
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def read_number(prompt):
    """Ask until the user types a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("  That is not a number, try again.")


def read_operator():
    """Ask until the user types one of + - * /."""
    while True:
        op = input("Operator (+ - * /): ").strip()
        if op in OPERATIONS:
            return op
        print("  Please enter one of: + - * /")


def format_number(x):
    """Show 5.0 as 5, but keep 2.5 as 2.5."""
    return str(int(x)) if x == int(x) else str(round(x, 10))


def main():
    print("=== Simple Calculator ===")
    while True:
        a = read_number("First number: ")
        op = read_operator()
        b = read_number("Second number: ")

        try:
            result = OPERATIONS[op](a, b)
            print(f"Result: {format_number(a)} {op} {format_number(b)} = {format_number(result)}")
        except ZeroDivisionError as err:
            print(f"Error: {err}")

        again = input("Another calculation? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
