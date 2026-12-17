filename = "daily_log.txt"
with open(filename, "a") as file:
    pass
def append_entry(filename, entry):
    with open(filename, "a") as file:
        file.write(entry + "\n")
    print("Log entry added successfully!")
def display_log(filename):
    with open(filename, "r") as file:
        data = file.readlines()
    if len(data) == 0:
        print("No entries found.")
    else:
        for i, entry in enumerate(data, start=1):
            print(i, entry.strip())
    print("Total Logged Entries:", len(data))
    
while True:

    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        entry = input("Enter log entry: ")
        append_entry(filename, entry)

    elif choice == "2":
        display_log(filename)

    elif choice == "3":
        print("Thank you for using Daily Log Book. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
