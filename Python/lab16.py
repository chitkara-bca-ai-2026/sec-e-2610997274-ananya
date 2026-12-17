def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def modulus(a, b):
    if b == 0:
        return None
    return a % b


def power(base, exp=2):
    return base ** exp


def format_number(n):
    if n == int(n):
        return int(n)
    return n


history = []

print("=" * 50)
print("     ENTERPRISE MODULAR UTILITY CALCULATOR")
print("=" * 50)

while True:
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    if choice in ["1", "2", "3", "4", "5", "6"]:
        a = float(input("Enter first number: "))

        if choice == "6":
            exp_text = input("Enter exponent (press Enter for default square): ")
            if exp_text == "":
                result = power(a)
                exp_shown = 2
            else:
                exp = float(exp_text)
                result = power(a, exp)
                exp_shown = format_number(exp)
            record = f"{format_number(a)} ^ {exp_shown} = {format_number(result)}"
            history.append(record)
            print("[RESULT]", record)
        else:
            b = float(input("Enter second number: "))
            if choice == "1":
                symbol, result = "+", add(a, b)
            elif choice == "2":
                symbol, result = "-", subtract(a, b)
            elif choice == "3":
                symbol, result = "*", multiply(a, b)
            elif choice == "4":
                symbol, result = "/", divide(a, b)
            else:
                symbol, result = "%", modulus(a, b)

            if result is None:
                print("[ERROR] Cannot divide by zero.")
            else:
                record = f"{format_number(a)} {symbol} {format_number(b)} = {format_number(result)}"
                history.append(record)
                print("[RESULT]", record)

    elif choice == "7":
        if len(history) == 0:
            print("\nNo calculations performed yet.")
        else:
            print("\n--- Calculation History ---")
            for i, item in enumerate(history, 1):
                print(f"{i}. {item}")

    elif choice == "8":
        print("\nThank you for using the Utility Calculator. Goodbye!")
        break

    else:
        print("\n[ERROR] Invalid choice. Please enter a number between 1 and 8.")