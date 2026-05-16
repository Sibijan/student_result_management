def calculate_grade(average: float) -> str:
    """Determine grade based on average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B+"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def get_pass_fail_status(average: float, passing_marks: float = 40.0) -> str:
    """Determine if student passed or failed."""
    if average >= passing_marks:
        return "✅ PASSED"
    else:
        return "❌ FAILED"


def get_valid_marks(subject: str) -> float:
    """Get valid marks (0-100) from user."""
    while True:
        try:
            marks = float(input(f"  Enter marks for {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("  ⚠️  Marks must be between 0 and 100.")
        except ValueError:
            print("  ⚠️  Please enter a valid number.")
