HISTORY_FILE = "history.txt"


def show_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("No history found.")
        return

    if not history:
        print("No history found.")
    else:
        print("\n----- Calculation History -----")
        for entry in history:
            print(entry)


def clear_history():
    with open(HISTORY_FILE, "w", encoding="utf-8"):
        pass
    print("History cleared successfully!")


def add_to_history(entry):
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write(entry + "\n")


def apply_operation(current, operator, value):
    if operator == "+":
        return current + value, None
    if operator == "-":
        return current - value, None
    if operator == "*":
        return current * value, None
    if operator == "**":
        return current ** value, None
    if operator == "%":
        if value == 0:
            return None, "Error: Modulo by zero is not allowed."
        return current % value, None
    if operator == "/":
        if value == 0:
            return None, "Error: Division by zero is not allowed."
        return current / value, None
    return None, f"Unsupported operator: {operator}"


def calculate():
    try:
        count = int(input("\nHow many values? (e.g., 2, 5, 10): "))
        if count < 2:
            print("At least 2 values are required for calculation.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    try:
        result = float(input("Value 1: "))
        expression = f"{result:g}"
        print(f"Current: {result:g}")
    except ValueError:
        print("Invalid number.")
        return

    for i in range(2, count + 1):
        operator = input(f"Step {i - 1} operator (+, -, *, /, **, %): ").strip()
        if operator not in ("+", "-", "*", "/", "**", "%"):
            print(f"Unsupported operator: {operator}")
            return

        try:
            num = float(input(f"Value {i}: "))
        except ValueError:
            print("Invalid number.")
            return

        # Input aavta j turant operation
        result, error = apply_operation(result, operator, num)
        if error:
            print(error)
            return

        expression += f" {operator} {num:g}"
        print(f"Live Operation: {expression}  -->  Running Result: {result:g}")

    final_entry = f"{expression} = {result:g}"
    print(f"\nFinal Result: {final_entry}")
    add_to_history(final_entry)


def main():
    print("===== Live Step-by-Step Calculator =====")
    while True:
        print("\nOptions: [1] Calculate  [2] History  [3] Clear History  [4] Exit")
        choice = input("Select Choice (1-4): ").strip()

        if choice == "1":
            calculate()
        elif choice == "2":
            show_history()
        elif choice == "3":
            clear_history()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please Select 1 TO 4 .")


if __name__ == "__main__":
    main()