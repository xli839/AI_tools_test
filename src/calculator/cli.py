from .core import add, multiply, subtract


OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
}


def main() -> None:
    operation = input("Operation (add/subtract/multiply): ").strip().lower()
    if operation not in OPERATIONS:
        raise SystemExit(f"Unknown operation: {operation}")

    a = float(input("First number: "))
    b = float(input("Second number: "))
    print(OPERATIONS[operation](a, b))


if __name__ == "__main__":
    main()
