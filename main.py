from student import Student
from grade_calculator import calculate_grade, get_pass_fail_status, get_valid_marks


def get_student_data() -> Student:
    """Collect student information and marks."""
    print("\n" + "-" * 40)
    name = input("Enter student name: ").strip()
    roll = input("Enter roll number: ").strip()

    student = Student(name or "Unknown", roll or "N/A")

    while True:
        try:
            num_subjects = int(input("Enter number of subjects: "))
            if num_subjects > 0:
                break
            print("⚠️  Must have at least 1 subject.")
        except ValueError:
            print("⚠️  Please enter a valid number.")

    print("\n📝 Enter marks for each subject:")
    for i in range(num_subjects):
        subject = input(f"  Subject {i + 1} name: ").strip() or f"Subject {i + 1}"
        marks = get_valid_marks(subject)
        student.add_marks(subject, marks)

    return student


def display_menu():
    """Display main menu."""
    print("\n" + "=" * 45)
    print("    📚 STUDENT RESULT MANAGEMENT SYSTEM")
    print("=" * 45)
    print("  1. Add Student & Calculate Result")
    print("  2. Exit")
    print("=" * 45)


def main():
    students_processed = []

    print("\n🎓 Welcome to the Student Result Management System!")

    while True:
        display_menu()
        choice = input("Enter your choice (1-2): ").strip()

        if choice == "1":
            student = get_student_data()

            average = student.get_average()
            grade = calculate_grade(average)
            status = get_pass_fail_status(average)

            student.display_result(grade, status)

            students_processed.append(student.name)
            print(f"\n📊 Total students processed: {len(students_processed)}")

        elif choice == "2":
            print(f"\n👋 Session complete!")
            print(f"   Processed {len(students_processed)} student(s).")
            print("   Goodbye!\n")
            break

        else:
            print("⚠️  Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
