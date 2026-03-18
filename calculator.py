# ─────────────────────────────────────────
#  Command-Line Calculator
# ─────────────────────────────────────────

def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  Invalid input – please enter a numeric value.\n")


def calculate(num1, operator, num2):
    """Perform the chosen operation and return the result."""
    if operator == "+":
        result = num1 + num2
        symbol = "+"
    elif operator == "-":
        result = num1 - num2
        symbol = "-"
    elif operator == "*":
        result = num1 * num2
        symbol = "×"
    elif operator == "/":
        if num2 == 0:
            return None, None          # signal a division-by-zero error
        result = num1 / num2
        symbol = "÷"
    else:
        return None, None

    return result, symbol


def format_number(n):
    """Show integers without a trailing .0 for cleaner output."""
    return int(n) if n == int(n) else n


def main():
    print("=" * 40)
    print("       Command-Line Calculator")
    print("=" * 40)

    while True:
        print("\nOperations:  + | - | * | /")
        print("Type  'quit'  to exit.\n")

        # ── First number ──────────────────────────
        raw = input("  Enter first number  : ").strip()
        if raw.lower() == "quit":
            break
        try:
            num1 = float(raw)
        except ValueError:
            print("  ⚠  Invalid input – please enter a numeric value.")
            continue

        # ── Operator ──────────────────────────────
        operator = input("  Enter operator      : ").strip()
        if operator.lower() == "quit":
            break
        if operator not in ("+", "-", "*", "/"):
            print(f"  ⚠  Unknown operator '{operator}'. Use +  -  *  /")
            continue

        # ── Second number ─────────────────────────
        raw2 = input("  Enter second number : ").strip()
        if raw2.lower() == "quit":
            break
        try:
            num2 = float(raw2)
        except ValueError:
            print("  ⚠  Invalid input – please enter a numeric value.")
            continue

        # ── Compute ───────────────────────────────
        result, symbol = calculate(num1, operator, num2)

        print("\n" + "-" * 40)
        if result is None:
            print("  ⚠  Error: Division by zero is undefined.")
        else:
            a = format_number(num1)
            b = format_number(num2)
            r = format_number(result)
            print(f"  {a}  {symbol}  {b}  =  {r}")
        print("-" * 40)

    print("\n  Thanks for using the calculator. Goodbye!")


if __name__ == "__main__":
    main()