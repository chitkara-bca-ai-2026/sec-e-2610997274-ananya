import os


def get_document_statistics(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
    line_count = len(lines)
    word_count = 0
    char_count = 0
    for line in lines:
        word_count += len(line.split())
        char_count += len(line)
    return line_count, word_count, char_count


def display_document(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
    print(f"--- Document Preview ({filename}) ---")
    for i, line in enumerate(lines, 1):
        print(f"{i:>3} | {line.rstrip()}")


filename = "document.txt"

if not os.path.exists(filename):
    with open(filename, "w") as f:
        f.write("Artificial Intelligence is transforming modern industries.\n")
        f.write("Python provides powerful libraries for text processing and data analysis.\n")
        f.write("Developers use file handling to store and retrieve persistent records.\n")
        f.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")

print("=" * 50)
print("        DOCUMENT STATISTICS ANALYZER")
print("=" * 50)

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        lines, words, chars = get_document_statistics(filename)
        print("=" * 16 + " DOCUMENT REPORT " + "=" * 16)
        print("Target File      :", filename)
        print("Total Lines      :", lines)
        print("Total Words      :", words)
        print("Total Characters :", chars)
        print("=" * 48)

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 3.")