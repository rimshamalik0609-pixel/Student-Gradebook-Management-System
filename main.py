
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
FILE_NAME = BASE_DIR / "students.csv"

FIELDS = ["name", "roll_number", "python", "math", "english"]


# Read Students
def read_students():

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                raise ValueError("CSV file is empty!")

            for field in FIELDS:
                if field not in reader.fieldnames:
                    raise KeyError(f"Missing column: {field}")

            return list(reader)

    except FileNotFoundError:
        print("Student CSV file not found!")
        return []

    except (ValueError, KeyError) as e:
        print("CSV Error:", e)
        return []


# Add Student
def add_student():

    print("\n===== ADD STUDENT =====")

    name = input("Enter name: ").strip()
    roll = input("Enter roll number: ").strip()

    if not name or not roll:
        print("Name and roll number are required!")
        return

    students = read_students()

    if any(s["roll_number"] == roll for s in students):
        print("Roll number already exists!")
        return

    try:
        marks = {
            "python": float(input("Python marks: ")),
            "math": float(input("Math marks: ")),
            "english": float(input("English marks: "))
        }

        for mark in marks.values():
            if not 0 <= mark <= 100:
                raise ValueError("Marks must be between 0 and 100.")

        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(file, fieldnames=FIELDS)

            if not FILE_NAME.exists() or FILE_NAME.stat().st_size == 0:
                writer.writeheader()

            writer.writerow({
                "name": name,
                "roll_number": roll,
                **marks
            })

        print("Student added successfully!")

    except ValueError as e:
        print("Invalid input:", e)


# View Students
def view_students():

    students = read_students()

    print("\n===== ALL STUDENTS =====")

    if not students:
        print("No student records found!")
        return

    for student in students:
        print(
            student["roll_number"],
            student["name"],
            student["python"],
            student["math"],
            student["english"]
        )


# Search Student
def search_student():

    roll = input("Enter roll number: ")

    try:
        students = read_students()

        for student in students:

            if student["roll_number"] == roll:
                print("\nStudent Found!")
                print(student)
                return

        raise LookupError("Student record not found!")

    except LookupError as e:
        print(e)


# Calculate Grade
def calculate_grade():

    roll = input("Enter roll number: ")

    try:
        students = read_students()

        for student in students:

            if student["roll_number"] == roll:

                marks = [
                    float(student["python"]),
                    float(student["math"]),
                    float(student["english"])
                ]

                if not all(0 <= m <= 100 for m in marks):
                    raise ValueError("Marks must be between 0 and 100.")

                total = sum(marks)
                average = total / 3

                if average >= 90:
                    grade = "A+"
                elif average >= 80:
                    grade = "A"
                elif average >= 70:
                    grade = "B"
                elif average >= 60:
                    grade = "C"
                elif average >= 50:
                    grade = "D"
                else:
                    grade = "F"

                print("\n===== STUDENT RESULT =====")
                print("Name:", student["name"])
                print("Roll Number:", roll)
                print("Total:", total, "/ 300")
                print("Average:", round(average, 2), "%")
                print("Grade:", grade)

                return

        raise LookupError("Student not found!")

    except (LookupError, ValueError, KeyError) as e:
        print("Error:", e)


# Main Menu
while True:

    print("\n===== STUDENT GRADEBOOK SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Calculate Grade")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        calculate_grade()

    elif choice == "5":
        print("Thank you for using Student Gradebook!")
        break

    else:
        print("Invalid choice!")
