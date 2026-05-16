class Student:
    """Represents a student with their marks and results."""

    def __init__(self, name: str, roll_number: str):
        self.name = name
        self.roll_number = roll_number
        self.subjects = {}  # subject_name: marks

    def add_marks(self, subject: str, marks: float):
        """Add marks for a subject."""
        self.subjects[subject] = marks

    def get_total(self) -> float:
        """Calculate total marks."""
        return sum(self.subjects.values())

    def get_average(self) -> float:
        """Calculate average marks."""
        if not self.subjects:
            return 0.0
        return self.get_total() / len(self.subjects)

    def display_result(self, grade: str, status: str):
        """Display the complete result card."""
        print("\n" + "=" * 50)
        print("           📋 STUDENT RESULT CARD")
        print("=" * 50)
        print(f"  Name        : {self.name}")
        print(f"  Roll Number : {self.roll_number}")
        print("-" * 50)
        print("  Subject-wise Marks:")

        for subject, marks in self.subjects.items():
            print(f"    • {subject:<15} : {marks:>6.1f}")

        print("-" * 50)
        print(f"  Total Marks : {self.get_total():.1f}")
        print(f"  Average     : {self.get_average():.2f}%")
        print(f"  Grade       : {grade}")
        print(f"  Status      : {status}")
        print("=" * 50)
