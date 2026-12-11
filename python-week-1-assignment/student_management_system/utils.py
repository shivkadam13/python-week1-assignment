"""Input validation and display helpers."""


def non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def integer(prompt, minimum=1, maximum=150, allow_blank=False):
    while True:
        value = input(prompt).strip()
        if allow_blank and not value:
            return None
        try:
            number = int(value)
            if minimum <= number <= maximum:
                return number
        except ValueError:
            pass
        print(f"Enter a whole number from {minimum} to {maximum}.")


def marks(prompt, allow_blank=False):
    while True:
        value = input(prompt).strip()
        if allow_blank and not value:
            return None
        try:
            number = float(value)
            if 0 <= number <= 100:
                return number
        except ValueError:
            pass
        print("Enter marks from 0 to 100.")


def show_students(students):
    if not students:
        print("No student records found.")
        return
    print("\n" + "=" * 78)
    print(f"{'ID':<12}{'Name':<24}{'Age':<8}{'Course':<22}{'Marks':>10}")
    print("-" * 78)
    for student in students:
        print(f"{student.student_id:<12}{student.name:<24}{student.age:<8}"
              f"{student.course:<22}{student.marks:>9.2f}")
    print("=" * 78)
