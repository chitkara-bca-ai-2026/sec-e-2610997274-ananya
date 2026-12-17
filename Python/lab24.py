import csv
import os


def print_table(rows):
    print(f"{'Roll No':<10}{'Name':<15}{'Subject':<12}Marks")
    print("-" * 44)
    for row in rows:
        print(f"{row['RollNo']:<10}{row['Name']:<15}{row['Subject']:<12}{row['Marks']}")
    print("=" * 44)


def read_all_students(filename):
    with open(filename, "r") as f:
        rows = list(csv.DictReader(f))
    print("=" * 13 + " ALL ENROLLED STUDENTS " + "=" * 13)
    print_table(rows)
    print("Total Records:", len(rows))


def filter_students_above_threshold(filename, threshold=50):
    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        rows = [row for row in reader if int(row["Marks"]) > threshold]
    print("=" * 10 + f" STUDENTS WITH MARKS > {threshold} " + "=" * 10)
    print_table(rows)
    print("Qualified Students Count:", len(rows))


filename = "students_data.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["RollNo", "Name", "Subject", "Marks"])
        writer.writerow([101, "Aman", "Python", 85])
        writer.writerow([102, "Riya", "Python", 92])
        writer.writerow([103, "Karan", "Python", 45])
        writer.writerow([104, "Neha", "Python", 78])
        writer.writerow([105, "Rohit", "Python", 38])
        writer.writerow([106, "Pooja", "Python", 62])

print("=" * 50)
print("     STUDENT RESULT ANALYSIS SYSTEM")
print("=" * 50)

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        read_all_students(filename)

    elif choice == "2":
        filter_students_above_threshold(filename)

    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 3.")