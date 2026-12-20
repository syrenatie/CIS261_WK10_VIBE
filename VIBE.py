# Glenda Nevarez
# CIS261
# WK10 VIBE Coding

import math


STUDENT_FILE = "student_grades.txt"


def calculate_grade(average):
    """Return a letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def calculate_average(test1, test2, test3):
    """Calculate the average of three test scores."""
    return (test1 + test2 + test3) / 3


def load_students():
    """Load student records from the data file."""
    students = []

    try:
        with open(STUDENT_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id = fields[0], fields[1]
                if not name or not student_id:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                try:
                    test1, test2, test3 = map(float, fields[2:5])
                    if any(
                        not math.isfinite(score) or not 0 <= score <= 100
                        for score in (test1, test2, test3)
                    ):
                        raise ValueError
                except ValueError:
                    print(f"Skipping invalid scores on line {line_number}.")
                    continue

                average = calculate_average(test1, test2, test3)
                students.append({
                    "name": name,
                    "id": student_id,
                    "test1": test1,
                    "test2": test2,
                    "test3": test3,
                    "average": average,
                    "grade": calculate_grade(average),
                })
    except FileNotFoundError:
        print("No saved student records found. Starting with an empty list.")
    except (OSError, UnicodeError) as error:
        print(f"Could not load student records: {error}")

    return students


def save_students(students):
    """Save all student records to the data file."""
    try:
        with open(STUDENT_FILE, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
        print(f"Student records saved to {STUDENT_FILE}.")
    except (OSError, UnicodeError) as error:
        print(f"Could not save student records: {error}")


def get_score(test_name):
    """Ask for a valid test score between 0 and 100."""
    while True:
        try:
            score = float(input(f"Enter {test_name} score (0-100): "))
            if math.isfinite(score) and 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def add_student(students):
    """Prompt for student details and add a new record."""
    print("\nAdd a Student")
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    if not name or not student_id:
        print("Name and student ID cannot be empty.")
        return
    if "|" in name or "|" in student_id:
        print("Name and student ID cannot contain the | character.")
        return

    test1 = get_score("Test 1")
    test2 = get_score("Test 2")
    test3 = get_score("Test 3")
    average = calculate_average(test1, test2, test3)
    students.append({
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_grade(average),
    })
    print(f"Added {name} with a {average:.2f} average and grade {calculate_grade(average)}.")


def display_students(students):
    """Display every student record in a formatted table."""
    if not students:
        print("\nThere are no student records to display.")
        return

    print(
        f"\n{'Name':<20} {'Student ID':<15} {'Test 1':>8} "
        f"{'Test 2':>8} {'Test 3':>8} {'Average':>9} {'Grade':>5}"
    )
    print("-" * 80)
    for student in students:
        print(
            f"{student['name']:<20} {student['id']:<15} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} "
            f"{student['grade']:>5}"
        )


def display_class_statistics(students):
    """Display the highest, lowest, and class average scores."""
    if not students:
        print("\nThere are no student records for class statistics.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)

    print(f"\nHighest average: {highest['name']} ({highest['average']:.2f})")
    print(f"Lowest average:  {lowest['name']} ({lowest['average']:.2f})")
    print(f"Class average:   {class_average:.2f}")


def search_students(students):
    """Find students whose names contain the entered search text."""
    search_text = input("\nEnter a name to search for: ").strip().casefold()
    if not search_text:
        print("Please enter a name to search for.")
        return

    matches = [
        student for student in students
        if search_text in student["name"].casefold()
    ]

    if matches:
        display_students(matches)
    else:
        print("No students matched that name.")


def main():
    students = load_students()

    while True:
        print("\nStudent Grade Calculator")
        print("1. Add a student")
        print("2. Display all students")
        print("3. Display class statistics")
        print("4. Search students by name")
        print("Press ESC to save and exit.")

        choice = input("Choose an option: ").strip()

        if choice == "\x1b" or choice.casefold() == "esc":
            save_students(students)
            print("Goodbye!")
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_class_statistics(students)
        elif choice == "4":
            search_students(students)
        else:
            print("Please choose 1, 2, 3, 4, or press ESC to exit.")


if __name__ == "__main__":
    main()